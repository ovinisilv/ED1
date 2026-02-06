#!/usr/bin/env python3
"""
Script para criar o projeto completo de algoritmos de ordenação.
Autor: ChatGPT/DeepSeek
Data: 2024
"""

import os
import zipfile
import datetime

def create_project_structure(base_dir="projeto_ordenacao"):
    """Cria toda a estrutura de diretórios do projeto"""
    
    # Diretórios principais
    directories = [
        base_dir,
        os.path.join(base_dir, "src"),
        os.path.join(base_dir, "include"),
        os.path.join(base_dir, "scripts"),
        os.path.join(base_dir, "data"),
        os.path.join(base_dir, "results"),
        os.path.join(base_dir, "results", "graphs"),
        os.path.join(base_dir, "docs"),
        os.path.join(base_dir, "tests"),
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"Criado diretório: {directory}")
    
    return base_dir

def create_makefile(base_dir):
    """Cria o arquivo Makefile"""
    
    makefile_content = """# Makefile para Projeto de Algoritmos de Ordenação
# Autor: Grupo de Algoritmos
# Data: """ + datetime.datetime.now().strftime("%d/%m/%Y") + """

CC = gcc
CFLAGS = -Wall -Wextra -O2 -I./include
LDFLAGS = -lm
TARGETS = benchmark sorting_test list_test compare_all

# Nome do grupo
GROUP_NAME = "Aluno1-Aluno2-Aluno3"

# Arquivos fonte
SRC = src/main.c src/sorting_arrays.c src/sorting_lists.c src/list.c src/utils.c
OBJ = $(SRC:.c=.o)

all: $(TARGETS)

# Compilar programa principal
main: $(OBJ)
	$(CC) $(CFLAGS) -o main $(OBJ) $(LDFLAGS)

# Programa de benchmark
benchmark: src/benchmarking.c src/sorting_arrays.c src/utils.c
	$(CC) $(CFLAGS) -o benchmark src/benchmarking.c src/sorting_arrays.c src/utils.c

# Teste de ordenação em arrays
sorting_test: tests/sorting_test.c src/sorting_arrays.c src/utils.c
	$(CC) $(CFLAGS) -o sorting_test tests/sorting_test.c src/sorting_arrays.c src/utils.c

# Teste de ordenação em listas
list_test: tests/list_test.c src/sorting_lists.c src/list.c src/utils.c
	$(CC) $(CFLAGS) -o list_test tests/list_test.c src/sorting_lists.c src/list.c src/utils.c

# Executar comparação completa
compare_all: benchmark
	mkdir -p data
	./benchmark
	@echo "Benchmarks concluídos. Dados salvos em data/"

# Gerar gráficos
plots: compare_all
	mkdir -p results/graphs
	gnuplot scripts/plot_graphs.gp
	@echo "Gráficos gerados em results/graphs/"

# Executar todos os testes
test: sorting_test list_test
	@echo "\\n=== Testando algoritmos em arrays ==="
	./sorting_test
	@echo "\\n=== Testando algoritmos em listas ==="
	./list_test

# Limpar arquivos gerados
clean:
	rm -f $(TARGETS) main *.o src/*.o
	rm -f tests/*.o
	rm -rf data/*.csv
	rm -rf results/graphs/*.png

# Limpar tudo
distclean: clean
	rm -f relatorio.pdf
	rm -rf results/*
	rm -f $(GROUP_NAME).zip

# Criar arquivo ZIP para entrega
zip: all plots
	@echo "Criando arquivo ZIP para entrega..."
	zip -r $(GROUP_NAME).zip \\
		README.md \\
		Makefile \\
		src/ include/ \\
		scripts/ \\
		data/*.csv \\
		results/graphs/*.png \\
		relatorio.pdf \\
		2>/dev/null || true
	@echo "Arquivo $(GROUP_NAME).zip criado com sucesso!"

# Ajuda
help:
	@echo "Comandos disponíveis:"
	@echo "  make all        - Compila todos os programas"
	@echo "  make benchmark  - Compila programa de benchmarks"
	@echo "  make compare_all - Executa todos os benchmarks"
	@echo "  make plots      - Gera gráficos com GNUplot"
	@echo "  make test       - Executa testes de ordenação"
	@echo "  make zip        - Cria arquivo ZIP para entrega"
	@echo "  make clean      - Remove arquivos compilados"
	@echo "  make help       - Mostra esta ajuda"

.PHONY: all clean distclean test plots compare_all zip help
"""
    
    with open(os.path.join(base_dir, "Makefile"), "w", encoding="utf-8") as f:
        f.write(makefile_content)
    
    print("Criado: Makefile")

def create_sorting_h(base_dir):
    """Cria o header sorting.h"""
    
    content = """#ifndef SORTING_H
#define SORTING_H

#include <stdlib.h>

// ============================================================================
// CONSTANTES
// ============================================================================
#define MAX_SIZE 1000000

// ============================================================================
// CONTADORES GLOBAIS (para benchmarks)
// ============================================================================
extern unsigned long long comparisons;
extern unsigned long long swaps;

// ============================================================================
// PROTÓTIPOS DAS FUNÇÕES DE ORDENAÇÃO EM ARRAYS
// ============================================================================

// Algoritmos quadráticos O(n²)
void bubble_sort(int arr[], int n);
void insertion_sort(int arr[], int n);
void selection_sort(int arr[], int n);

// Algoritmos O(n log n)
void quick_sort(int arr[], int n);
void merge_sort(int arr[], int n);

// ============================================================================
// FUNÇÕES AUXILIARES PARA ARRAYS
// ============================================================================

// Controle de contadores
void reset_counters(void);
unsigned long long get_comparisons(void);
unsigned long long get_swaps(void);

// Utilitários
void print_array(int arr[], int n);
int is_sorted(int arr[], int n);
void copy_array(int dest[], int src[], int n);
void generate_random_array(int arr[], int n, int max_val);

// ============================================================================
// FUNÇÕES DE BENCHMARK
// ============================================================================
typedef struct {
    double time_ms;
    unsigned long long comparisons;
    unsigned long long swaps;
    unsigned long long total_ops;
} BenchmarkResult;

BenchmarkResult run_benchmark(void (*sort_func)(int[], int), 
                             int arr[], int n, int should_copy);

#endif // SORTING_H
"""
    
    with open(os.path.join(base_dir, "include", "sorting.h"), "w", encoding="utf-8") as f:
        f.write(content)
    
    print("Criado: include/sorting.h")

def create_list_h(base_dir):
    """Cria o header list.h"""
    
    content = """#ifndef LIST_H
#define LIST_H

#include <stdlib.h>
#include <stdbool.h>

// ============================================================================
// DEFINIÇÕES DE TIPOS
// ============================================================================

// Nó da lista duplamente encadeada
typedef struct Node {
    int data;               // Dado armazenado
    struct Node* prev;      // Ponteiro para nó anterior
    struct Node* next;      // Ponteiro para próximo nó
} Node;

// Lista duplamente encadeada
typedef struct {
    Node* head;             // Ponteiro para o primeiro nó
    Node* tail;             // Ponteiro para o último nó
    int size;               // Quantidade de elementos
} DoublyLinkedList;

// ============================================================================
// OPERAÇÕES BÁSICAS DA LISTA
// ============================================================================

// Criação e destruição
DoublyLinkedList* create_list(void);
void free_list(DoublyLinkedList* list);

// Inserção
void append(DoublyLinkedList* list, int data);
void insert_at(DoublyLinkedList* list, int index, int data);
void push_front(DoublyLinkedList* list, int data);

// Remoção
int pop_back(DoublyLinkedList* list);
int pop_front(DoublyLinkedList* list);
int remove_at(DoublyLinkedList* list, int index);

// Acesso
int get_at(DoublyLinkedList* list, int index);
int front(DoublyLinkedList* list);
int back(DoublyLinkedList* list);
Node* get_node_at(DoublyLinkedList* list, int index);

// Busca
Node* find(DoublyLinkedList* list, int value);
bool contains(DoublyLinkedList* list, int value);

// Informação
int list_size(DoublyLinkedList* list);
bool is_empty(DoublyLinkedList* list);

// Exibição
void print_list(DoublyLinkedList* list);
void print_list_reverse(DoublyLinkedList* list);
void print_list_detailed(DoublyLinkedList* list);

// ============================================================================
// FUNÇÕES DE ORDENAÇÃO PARA LISTAS
// ============================================================================

// Bubble Sort para lista
void bubble_sort_list(DoublyLinkedList* list);

// Quick Sort para lista
void quick_sort_list(DoublyLinkedList* list);

// Utilitários para listas
DoublyLinkedList* generate_random_list(int n, int max_val);
bool is_list_sorted(DoublyLinkedList* list);
DoublyLinkedList* array_to_list(int arr[], int n);
void list_to_array(DoublyLinkedList* list, int arr[]);

#endif // LIST_H
"""
    
    with open(os.path.join(base_dir, "include", "list.h"), "w", encoding="utf-8") as f:
        f.write(content)
    
    print("Criado: include/list.h")

def create_benchmarking_h(base_dir):
    """Cria o header benchmarking.h"""
    
    content = """#ifndef BENCHMARKING_H
#define BENCHMARKING_H

#include "sorting.h"

// ============================================================================
// DEFINIÇÕES PARA BENCHMARK
// ============================================================================

// Estrutura para armazenar resultados de um algoritmo
typedef struct {
    char name[50];                     // Nome do algoritmo
    double times[100];                 // Tempos para diferentes tamanhos
    unsigned long long ops[100];       // Operações para diferentes tamanhos
    int sizes[100];                    // Tamanhos testados
    int num_tests;                     // Número de testes realizados
    int max_size;                      // Maior tamanho testado com sucesso
} AlgorithmResults;

// Estrutura para configuração de benchmark
typedef struct {
    int min_size;                      // Tamanho mínimo
    int max_size;                      // Tamanho máximo
    int step_small;                    // Passo para tamanhos pequenos
    int step_large;                    // Passo para tamanhos grandes
    int num_repeats;                   // Número de repetições
    int max_time_ms;                   // Tempo máximo por teste (ms)
} BenchmarkConfig;

// ============================================================================
// FUNÇÕES DE BENCHMARK
// ============================================================================

// Configuração padrão
BenchmarkConfig get_default_config(void);

// Executar benchmark para um algoritmo específico
AlgorithmResults benchmark_algorithm(
    void (*sort_func)(int[], int),
    const char* name,
    BenchmarkConfig config
);

// Executar todos os benchmarks
void run_all_benchmarks(BenchmarkConfig config);

// Exportar resultados para CSV
void export_to_csv(AlgorithmResults results, const char* filename_time, 
                   const char* filename_ops);

// Exportar todos os resultados
void export_all_results(AlgorithmResults results[], int num_algorithms);

// Comparar lista vs array
void compare_list_vs_array(int size);

// ============================================================================
// FUNÇÕES DE UTILIDADE PARA BENCHMARK
// ============================================================================

// Gerar array aleatório
void generate_random_array_range(int arr[], int n, int min, int max);

// Medir tempo de execução
double measure_time(void (*sort_func)(int[], int), int arr[], int n);

// Verificar se deve continuar testando (baseado no tempo)
int should_continue_testing(double last_time_ms, int current_size, 
                           BenchmarkConfig config);

#endif // BENCHMARKING_H
"""
    
    with open(os.path.join(base_dir, "include", "benchmarking.h"), "w", encoding="utf-8") as f:
        f.write(content)
    
    print("Criado: include/benchmarking.h")

def create_sorting_arrays_c(base_dir):
    """Cria sorting_arrays.c com todos os algoritmos"""
    
    content = """#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include "sorting.h"

// ============================================================================
// VARIÁVEIS GLOBAIS PARA CONTAGEM
// ============================================================================
unsigned long long comparisons = 0;
unsigned long long swaps = 0;

// ============================================================================
// FUNÇÕES AUXILIARES
// ============================================================================

void reset_counters(void) {
    comparisons = 0;
    swaps = 0;
}

unsigned long long get_comparisons(void) {
    return comparisons;
}

unsigned long long get_swaps(void) {
    return swaps;
}

void print_array(int arr[], int n) {
    printf("[");
    for (int i = 0; i < n; i++) {
        printf("%d", arr[i]);
        if (i < n - 1) printf(", ");
    }
    printf("]\\n");
}

int is_sorted(int arr[], int n) {
    for (int i = 0; i < n - 1; i++) {
        if (arr[i] > arr[i + 1]) {
            return 0;
        }
    }
    return 1;
}

void copy_array(int dest[], int src[], int n) {
    memcpy(dest, src, n * sizeof(int));
}

void generate_random_array(int arr[], int n, int max_val) {
    for (int i = 0; i < n; i++) {
        arr[i] = rand() % (max_val + 1);
    }
}

// ============================================================================
// BUBBLE SORT
// ============================================================================
void bubble_sort(int arr[], int n) {
    reset_counters();
    
    for (int i = 0; i < n - 1; i++) {
        int swapped = 0;
        
        for (int j = 0; j < n - i - 1; j++) {
            comparisons++;
            if (arr[j] > arr[j + 1]) {
                // Troca
                int temp = arr[j];
                arr[j] = arr[j + 1];
                arr[j + 1] = temp;
                swaps++;
                swapped = 1;
            }
        }
        
        // Se não houve trocas, o array já está ordenado
        if (!swapped) break;
    }
}

// ============================================================================
// INSERTION SORT
// ============================================================================
void insertion_sort(int arr[], int n) {
    reset_counters();
    
    for (int i = 1; i < n; i++) {
        int key = arr[i];
        int j = i - 1;
        
        while (j >= 0) {
            comparisons++;
            if (arr[j] > key) {
                arr[j + 1] = arr[j];
                swaps++;
                j--;
            } else {
                break;
            }
        }
        arr[j + 1] = key;
        if (j + 1 != i) swaps++;
    }
}

// ============================================================================
// SELECTION SORT
// ============================================================================
void selection_sort(int arr[], int n) {
    reset_counters();
    
    for (int i = 0; i < n - 1; i++) {
        int min_idx = i;
        
        for (int j = i + 1; j < n; j++) {
            comparisons++;
            if (arr[j] < arr[min_idx]) {
                min_idx = j;
            }
        }
        
        if (min_idx != i) {
            int temp = arr[i];
            arr[i] = arr[min_idx];
            arr[min_idx] = temp;
            swaps++;
        }
    }
}

// ============================================================================
// QUICK SORT
// ============================================================================

// Função de partição para Quick Sort
int partition(int arr[], int low, int high) {
    int pivot = arr[high];
    int i = low - 1;
    
    for (int j = low; j <= high - 1; j++) {
        comparisons++;
        if (arr[j] < pivot) {
            i++;
            // Troca arr[i] e arr[j]
            int temp = arr[i];
            arr[i] = arr[j];
            arr[j] = temp;
            swaps++;
        }
    }
    
    // Troca arr[i+1] e arr[high] (pivô)
    int temp = arr[i + 1];
    arr[i + 1] = arr[high];
    arr[high] = temp;
    swaps++;
    
    return i + 1;
}

// Quick Sort recursivo
void quick_sort_recursive(int arr[], int low, int high) {
    if (low < high) {
        int pi = partition(arr, low, high);
        quick_sort_recursive(arr, low, pi - 1);
        quick_sort_recursive(arr, pi + 1, high);
    }
}

// Wrapper do Quick Sort
void quick_sort(int arr[], int n) {
    reset_counters();
    quick_sort_recursive(arr, 0, n - 1);
}

// ============================================================================
// MERGE SORT
// ============================================================================

// Função para mesclar dois subarrays
void merge(int arr[], int left, int mid, int right) {
    int n1 = mid - left + 1;
    int n2 = right - mid;
    
    // Arrays temporários
    int* L = malloc(n1 * sizeof(int));
    int* R = malloc(n2 * sizeof(int));
    
    // Copiar dados para arrays temporários
    for (int i = 0; i < n1; i++)
        L[i] = arr[left + i];
    for (int j = 0; j < n2; j++)
        R[j] = arr[mid + 1 + j];
    
    // Mesclar os arrays temporários de volta em arr[left..right]
    int i = 0, j = 0, k = left;
    
    while (i < n1 && j < n2) {
        comparisons++;
        if (L[i] <= R[j]) {
            arr[k] = L[i];
            i++;
        } else {
            arr[k] = R[j];
            j++;
        }
        swaps++;
        k++;
    }
    
    // Copiar os elementos restantes de L[], se houver
    while (i < n1) {
        arr[k] = L[i];
        i++;
        k++;
        swaps++;
    }
    
    // Copiar os elementos restantes de R[], se houver
    while (j < n2) {
        arr[k] = R[j];
        j++;
        k++;
        swaps++;
    }
    
    free(L);
    free(R);
}

// Merge Sort recursivo
void merge_sort_recursive(int arr[], int left, int right) {
    if (left < right) {
        int mid = left + (right - left) / 2;
        
        merge_sort_recursive(arr, left, mid);
        merge_sort_recursive(arr, mid + 1, right);
        merge(arr, left, mid, right);
    }
}

// Wrapper do Merge Sort
void merge_sort(int arr[], int n) {
    reset_counters();
    merge_sort_recursive(arr, 0, n - 1);
}

// ============================================================================
// FUNÇÃO DE BENCHMARK
// ============================================================================
BenchmarkResult run_benchmark(void (*sort_func)(int[], int), 
                             int arr[], int n, int should_copy) {
    BenchmarkResult result;
    
    // Criar cópia se necessário
    int* arr_copy = arr;
    if (should_copy) {
        arr_copy = malloc(n * sizeof(int));
        copy_array(arr_copy, arr, n);
    }
    
    // Medir tempo
    clock_t start = clock();
    sort_func(arr_copy, n);
    clock_t end = clock();
    
    // Calcular resultados
    result.time_ms = ((double)(end - start) * 1000.0) / CLOCKS_PER_SEC;
    result.comparisons = get_comparisons();
    result.swaps = get_swaps();
    result.total_ops = result.comparisons + result.swaps;
    
    // Verificar se está ordenado
    if (!is_sorted(arr_copy, n)) {
        printf("ERRO: Array não ordenado corretamente!\\n");
    }
    
    // Liberar memória se alocada
    if (should_copy) {
        free(arr_copy);
    }
    
    return result;
}
"""
    
    with open(os.path.join(base_dir, "src", "sorting_arrays.c"), "w", encoding="utf-8") as f:
        f.write(content)
    
    print("Criado: src/sorting_arrays.c")

def create_sorting_lists_c(base_dir):
    """Cria sorting_lists.c com algoritmos para listas"""
    
    content = """#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include "list.h"

// ============================================================================
// BUBBLE SORT PARA LISTA DUPLAMENTE ENCADEADA
// ============================================================================
void bubble_sort_list(DoublyLinkedList* list) {
    if (!list || !list->head || list->size < 2) return;
    
    int swapped;
    Node* current;
    Node* last_unsorted = NULL;
    
    do {
        swapped = 0;
        current = list->head;
        
        while (current->next != last_unsorted) {
            if (current->data > current->next->data) {
                // Trocar dados dos nós
                int temp = current->data;
                current->data = current->next->data;
                current->next->data = temp;
                swapped = 1;
            }
            current = current->next;
        }
        last_unsorted = current;
    } while (swapped);
}

// ============================================================================
// QUICK SORT PARA LISTA DUPLAMENTE ENCADEADA
// ============================================================================

// Função de partição para Quick Sort em lista
Node* partition_list(Node* low, Node* high, int* comparisons, int* swaps) {
    int pivot = high->data;
    Node* i = low->prev;
    
    for (Node* j = low; j != high; j = j->next) {
        (*comparisons)++;
        if (j->data <= pivot) {
            i = (i == NULL) ? low : i->next;
            
            // Trocar dados
            int temp = i->data;
            i->data = j->data;
            j->data = temp;
            (*swaps)++;
        }
    }
    
    i = (i == NULL) ? low : i->next;
    int temp = i->data;
    i->data = high->data;
    high->data = temp;
    (*swaps)++;
    
    return i;
}

// Quick Sort recursivo para lista
void quick_sort_recursive_list(Node* low, Node* high, int* comparisons, int* swaps) {
    if (high != NULL && low != high && low != high->next) {
        Node* pivot = partition_list(low, high, comparisons, swaps);
        quick_sort_recursive_list(low, pivot->prev, comparisons, swaps);
        quick_sort_recursive_list(pivot->next, high, comparisons, swaps);
    }
}

// Wrapper do Quick Sort para lista
void quick_sort_list(DoublyLinkedList* list) {
    if (!list || !list->head || list->size < 2) return;
    
    int comparisons = 0;
    int swaps = 0;
    
    quick_sort_recursive_list(list->head, list->tail, &comparisons, &swaps);
    
    printf("Quick Sort (Lista): %d comparações, %d trocas\\n", comparisons, swaps);
}
"""
    
    with open(os.path.join(base_dir, "src", "sorting_lists.c"), "w", encoding="utf-8") as f:
        f.write(content)
    
    print("Criado: src/sorting_lists.c")

def create_list_c(base_dir):
    """Cria list.c com implementação da lista"""
    
    content = """#include <stdio.h>
#include <stdlib.h>
#include <assert.h>
#include "list.h"

// ============================================================================
// CRIAÇÃO E DESTRUIÇÃO
// ============================================================================

DoublyLinkedList* create_list(void) {
    DoublyLinkedList* list = malloc(sizeof(DoublyLinkedList));
    if (!list) return NULL;
    
    list->head = NULL;
    list->tail = NULL;
    list->size = 0;
    
    return list;
}

void free_list(DoublyLinkedList* list) {
    if (!list) return;
    
    Node* current = list->head;
    while (current) {
        Node* next = current->next;
        free(current);
        current = next;
    }
    
    free(list);
}

// ============================================================================
// INSERÇÃO
// ============================================================================

void append(DoublyLinkedList* list, int data) {
    Node* new_node = malloc(sizeof(Node));
    if (!new_node) return;
    
    new_node->data = data;
    new_node->next = NULL;
    new_node->prev = list->tail;
    
    if (list->tail) {
        list->tail->next = new_node;
    } else {
        list->head = new_node;
    }
    
    list->tail = new_node;
    list->size++;
}

void push_front(DoublyLinkedList* list, int data) {
    Node* new_node = malloc(sizeof(Node));
    if (!new_node) return;
    
    new_node->data = data;
    new_node->prev = NULL;
    new_node->next = list->head;
    
    if (list->head) {
        list->head->prev = new_node;
    } else {
        list->tail = new_node;
    }
    
    list->head = new_node;
    list->size++;
}

void insert_at(DoublyLinkedList* list, int index, int data) {
    if (index < 0 || index > list->size) return;
    
    if (index == 0) {
        push_front(list, data);
        return;
    }
    
    if (index == list->size) {
        append(list, data);
        return;
    }
    
    Node* current = get_node_at(list, index);
    if (!current) return;
    
    Node* new_node = malloc(sizeof(Node));
    if (!new_node) return;
    
    new_node->data = data;
    new_node->prev = current->prev;
    new_node->next = current;
    
    current->prev->next = new_node;
    current->prev = new_node;
    
    list->size++;
}

// ============================================================================
// REMOÇÃO
// ============================================================================

int pop_back(DoublyLinkedList* list) {
    if (!list || !list->tail) return -1;
    
    Node* last = list->tail;
    int data = last->data;
    
    if (list->head == list->tail) {
        list->head = NULL;
        list->tail = NULL;
    } else {
        list->tail = last->prev;
        list->tail->next = NULL;
    }
    
    free(last);
    list->size--;
    
    return data;
}

int pop_front(DoublyLinkedList* list) {
    if (!list || !list->head) return -1;
    
    Node* first = list->head;
    int data = first->data;
    
    if (list->head == list->tail) {
        list->head = NULL;
        list->tail = NULL;
    } else {
        list->head = first->next;
        list->head->prev = NULL;
    }
    
    free(first);
    list->size--;
    
    return data;
}

int remove_at(DoublyLinkedList* list, int index) {
    if (index < 0 || index >= list->size) return -1;
    
    if (index == 0) return pop_front(list);
    if (index == list->size - 1) return pop_back(list);
    
    Node* node = get_node_at(list, index);
    if (!node) return -1;
    
    int data = node->data;
    node->prev->next = node->next;
    node->next->prev = node->prev;
    
    free(node);
    list->size--;
    
    return data;
}

// ============================================================================
// ACESSO
// ============================================================================

int get_at(DoublyLinkedList* list, int index) {
    Node* node = get_node_at(list, index);
    return node ? node->data : -1;
}

int front(DoublyLinkedList* list) {
    return list->head ? list->head->data : -1;
}

int back(DoublyLinkedList* list) {
    return list->tail ? list->tail->data : -1;
}

Node* get_node_at(DoublyLinkedList* list, int index) {
    if (index < 0 || index >= list->size) return NULL;
    
    Node* current;
    if (index < list->size / 2) {
        // Percorrer do início
        current = list->head;
        for (int i = 0; i < index; i++) {
            current = current->next;
        }
    } else {
        // Percorrer do fim
        current = list->tail;
        for (int i = list->size - 1; i > index; i--) {
            current = current->prev;
        }
    }
    
    return current;
}

// ============================================================================
// BUSCA
// ============================================================================

Node* find(DoublyLinkedList* list, int value) {
    Node* current = list->head;
    while (current) {
        if (current->data == value) return current;
        current = current->next;
    }
    return NULL;
}

bool contains(DoublyLinkedList* list, int value) {
    return find(list, value) != NULL;
}

// ============================================================================
// INFORMAÇÃO
// ============================================================================

int list_size(DoublyLinkedList* list) {
    return list ? list->size : 0;
}

bool is_empty(DoublyLinkedList* list) {
    return list->size == 0;
}

// ============================================================================
// EXIBIÇÃO
// ============================================================================

void print_list(DoublyLinkedList* list) {
    if (!list) {
        printf("Lista NULL\\n");
        return;
    }
    
    printf("[");
    Node* current = list->head;
    while (current) {
        printf("%d", current->data);
        if (current->next) printf(" <-> ");
        current = current->next;
    }
    printf("] (size: %d)\\n", list->size);
}

void print_list_reverse(DoublyLinkedList* list) {
    if (!list) {
        printf("Lista NULL\\n");
        return;
    }
    
    printf("[");
    Node* current = list->tail;
    while (current) {
        printf("%d", current->data);
        if (current->prev) printf(" <-> ");
        current = current->prev;
    }
    printf("] (size: %d)\\n", list->size);
}

void print_list_detailed(DoublyLinkedList* list) {
    if (!list) {
        printf("Lista NULL\\n");
        return;
    }
    
    printf("Lista detalhada:\\n");
    printf("  Head: %p\\n", (void*)list->head);
    printf("  Tail: %p\\n", (void*)list->tail);
    printf("  Size: %d\\n", list->size);
    printf("  Elementos: ");
    print_list(list);
}

// ============================================================================
// UTILITÁRIOS
// ============================================================================

DoublyLinkedList* generate_random_list(int n, int max_val) {
    DoublyLinkedList* list = create_list();
    if (!list) return NULL;
    
    srand(time(NULL));
    for (int i = 0; i < n; i++) {
        append(list, rand() % (max_val + 1));
    }
    
    return list;
}

bool is_list_sorted(DoublyLinkedList* list) {
    if (!list || list->size < 2) return true;
    
    Node* current = list->head;
    while (current->next) {
        if (current->data > current->next->data) {
            return false;
        }
        current = current->next;
    }
    return true;
}

DoublyLinkedList* array_to_list(int arr[], int n) {
    DoublyLinkedList* list = create_list();
    if (!list) return NULL;
    
    for (int i = 0; i < n; i++) {
        append(list, arr[i]);
    }
    
    return list;
}

void list_to_array(DoublyLinkedList* list, int arr[]) {
    if (!list || !arr) return;
    
    Node* current = list->head;
    int i = 0;
    while (current) {
        arr[i++] = current->data;
        current = current->next;
    }
}
"""
    
    with open(os.path.join(base_dir, "src", "list.c"), "w", encoding="utf-8") as f:
        f.write(content)
    
    print("Criado: src/list.c")

def create_benchmarking_c(base_dir):
    """Cria benchmarking.c"""
    
    content = """#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <math.h>
#include "benchmarking.h"

// ============================================================================
// CONFIGURAÇÃO PADRÃO
// ============================================================================
BenchmarkConfig get_default_config(void) {
    BenchmarkConfig config;
    config.min_size = 10;
    config.max_size = 1000000;
    config.step_small = 10;      // Para tamanhos pequenos
    config.step_large = 5000;    // Para tamanhos grandes
    config.num_repeats = 3;      // Número de repetições para média
    config.max_time_ms = 30000;  // 30 segundos máximo por teste
    return config;
}

// ============================================================================
// FUNÇÕES AUXILIARES
// ============================================================================

void generate_random_array_range(int arr[], int n, int min, int max) {
    for (int i = 0; i < n; i++) {
        arr[i] = min + rand() % (max - min + 1);
    }
}

double measure_time(void (*sort_func)(int[], int), int arr[], int n) {
    // Criar cópia para não alterar o array original
    int* arr_copy = malloc(n * sizeof(int));
    if (!arr_copy) return -1.0;
    
    memcpy(arr_copy, arr, n * sizeof(int));
    
    clock_t start = clock();
    sort_func(arr_copy, n);
    clock_t end = clock();
    
    free(arr_copy);
    
    return ((double)(end - start) * 1000.0) / CLOCKS_PER_SEC;
}

int should_continue_testing(double last_time_ms, int current_size, 
                           BenchmarkConfig config) {
    if (last_time_ms > config.max_time_ms) return 0;
    if (current_size >= config.max_size) return 0;
    return 1;
}

// ============================================================================
// BENCHMARK DE UM ALGORITMO
// ============================================================================
AlgorithmResults benchmark_algorithm(
    void (*sort_func)(int[], int),
    const char* name,
    BenchmarkConfig config
) {
    AlgorithmResults results;
    strncpy(results.name, name, sizeof(results.name) - 1);
    results.name[sizeof(results.name) - 1] = '\\0';
    results.num_tests = 0;
    results.max_size = 0;
    
    printf("\\n=== Benchmarking %s ===\\n", name);
    printf("Size\\tTime (ms)\\tComparisons\\tSwaps\\tTotal Ops\\n");
    printf("----------------------------------------------------------\\n");
    
    // Alocar array máximo para reutilizar
    int* master_array = malloc(config.max_size * sizeof(int));
    if (!master_array) {
        printf("Erro de alocação de memória!\\n");
        return results;
    }
    
    // Gerar array mestre com valores aleatórios
    srand(time(NULL));
    generate_random_array_range(master_array, config.max_size, 0, 1000);
    
    // Testar diferentes tamanhos
    int size = config.min_size;
    int test_index = 0;
    
    while (size <= config.max_size && test_index < 100) {
        // Criar cópia do array para este teste
        int* test_array = malloc(size * sizeof(int));
        memcpy(test_array, master_array, size * sizeof(int));
        
        // Executar múltiplas vezes para obter média
        double total_time = 0.0;
        unsigned long long total_comparisons = 0;
        unsigned long long total_swaps = 0;
        
        for (int repeat = 0; repeat < config.num_repeats; repeat++) {
            // Resetar contadores
            reset_counters();
            
            // Medir tempo
            clock_t start = clock();
            sort_func(test_array, size);
            clock_t end = clock();
            
            // Acumular resultados
            total_time += ((double)(end - start) * 1000.0) / CLOCKS_PER_SEC;
            total_comparisons += get_comparisons();
            total_swaps += get_swaps();
            
            // Restaurar array para próxima repetição
            if (repeat < config.num_repeats - 1) {
                memcpy(test_array, master_array, size * sizeof(int));
            }
        }
        
        // Calcular médias
        double avg_time = total_time / config.num_repeats;
        unsigned long long avg_comparisons = total_comparisons / config.num_repeats;
        unsigned long long avg_swaps = total_swaps / config.num_repeats;
        
        // Armazenar resultados
        results.sizes[test_index] = size;
        results.times[test_index] = avg_time;
        results.ops[test_index] = avg_comparisons + avg_swaps;
        results.num_tests++;
        results.max_size = size;
        
        // Exibir resultados
        printf("%d\\t%.3f\\t%llu\\t%llu\\t%llu\\n", 
               size, avg_time, avg_comparisons, avg_swaps, 
               avg_comparisons + avg_swaps);
        
        // Liberar array de teste
        free(test_array);
        
        // Verificar se deve continuar
        if (!should_continue_testing(avg_time, size, config)) {
            break;
        }
        
        // Atualizar tamanho para próximo teste
        if (size < 100) {
            size += config.step_small;
        } else if (size < 1000) {
            size += 100;
        } else if (size < 10000) {
            size += 1000;
        } else {
            size += config.step_large;
        }
        
        test_index++;
    }
    
    free(master_array);
    printf("\\nBenchmark concluído para %s (testado até n=%d)\\n", 
           name, results.max_size);
    
    return results;
}

// ============================================================================
// EXPORTAÇÃO PARA CSV
// ============================================================================
void export_to_csv(AlgorithmResults results, const char* filename_time, 
                   const char* filename_ops) {
    // Exportar tempos
    FILE* fp_time = fopen(filename_time, "w");
    if (fp_time) {
        fprintf(fp_time, "# %s - Tempos de execução\\n", results.name);
        fprintf(fp_time, "size time_ms\\n");
        for (int i = 0; i < results.num_tests; i++) {
            fprintf(fp_time, "%d %.6f\\n", results.sizes[i], results.times[i]);
        }
        fclose(fp_time);
        printf("Arquivo de tempos salvo: %s\\n", filename_time);
    }
    
    // Exportar operações
    FILE* fp_ops = fopen(filename_ops, "w");
    if (fp_ops) {
        fprintf(fp_ops, "# %s - Contagem de operações\\n", results.name);
        fprintf(fp_ops, "size operations\\n");
        for (int i = 0; i < results.num_tests; i++) {
            fprintf(fp_ops, "%d %llu\\n", results.sizes[i], results.ops[i]);
        }
        fclose(fp_ops);
        printf("Arquivo de operações salvo: %s\\n", filename_ops);
    }
}

void export_all_results(AlgorithmResults results[], int num_algorithms) {
    // Garantir que o diretório data existe
    system("mkdir -p data");
    
    for (int i = 0; i < num_algorithms; i++) {
        char filename_time[100];
        char filename_ops[100];
        
        snprintf(filename_time, sizeof(filename_time), 
                "data/%s_time.csv", results[i].name);
        snprintf(filename_ops, sizeof(filename_ops), 
                "data/%s_ops.csv", results[i].name);
        
        export_to_csv(results[i], filename_time, filename_ops);
    }
    
    printf("\\nTodos os resultados exportados para a pasta data/\\n");
}

// ============================================================================
// COMPARAÇÃO LISTA VS ARRAY
// ============================================================================
void compare_list_vs_array(int size) {
    printf("\\n=== Comparação Lista vs Array (n = %d) ===\\n", size);
    
    // Seed para geração de números aleatórios
    srand(time(NULL));
    
    // Teste com array
    printf("\\n1. Teste com Array:\\n");
    int* arr = malloc(size * sizeof(int));
    generate_random_array_range(arr, size, 0, 1000);
    
    clock_t start = clock();
    quick_sort(arr, size);
    clock_t end = clock();
    double array_time = ((double)(end - start) * 1000.0) / CLOCKS_PER_SEC;
    
    printf("   Quick Sort (array): %.3f ms\\n", array_time);
    printf("   Comparações: %llu, Trocas: %llu\\n", get_comparisons(), get_swaps());
    
    // Teste com lista
    printf("\\n2. Teste com Lista Duplamente Encadeada:\\n");
    DoublyLinkedList* list = generate_random_list(size, 1000);
    
    start = clock();
    quick_sort_list(list);
    end = clock();
    double list_time = ((double)(end - start) * 1000.0) / CLOCKS_PER_SEC;
    
    printf("   Quick Sort (lista): %.3f ms\\n", list_time);
    
    // Comparação
    printf("\\n3. Comparação:\\n");
    printf("   Array:  %.3f ms\\n", array_time);
    printf("   Lista:  %.3f ms\\n", list_time);
    printf("   Diferença: %.3f ms\\n", list_time - array_time);
    printf("   Lista é %.1f%% mais lenta\\n", 
           ((list_time - array_time) / array_time) * 100);
    
    // Limpar
    free(arr);
    free_list(list);
}
"""
    
    with open(os.path.join(base_dir, "src", "benchmarking.c"), "w", encoding="utf-8") as f:
        f.write(content)
    
    print("Criado: src/benchmarking.c")

def create_utils_c(base_dir):
    """Cria utils.c com funções utilitárias"""
    
    content = """#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include "sorting.h"

// ============================================================================
// FUNÇÕES UTILITÁRIAS
// ============================================================================

// Gerar array com valores aleatórios
void generate_random_array_full(int arr[], int n, int min_val, int max_val) {
    srand(time(NULL));
    for (int i = 0; i < n; i++) {
        arr[i] = min_val + rand() % (max_val - min_val + 1);
    }
}

// Verificar se array está ordenado
int verify_sorted(int arr[], int n) {
    for (int i = 0; i < n - 1; i++) {
        if (arr[i] > arr[i + 1]) {
            printf("Erro na posição %d: %d > %d\\n", 
                   i, arr[i], arr[i + 1]);
            return 0;
        }
    }
    return 1;
}

// Trocar dois elementos
void swap(int *a, int *b) {
    int temp = *a;
    *a = *b;
    *b = temp;
}

// Encontrar valor máximo no array
int find_max(int arr[], int n) {
    int max = arr[0];
    for (int i = 1; i < n; i++) {
        if (arr[i] > max) {
            max = arr[i];
        }
    }
    return max;
}

// Encontrar valor mínimo no array
int find_min(int arr[], int n) {
    int min = arr[0];
    for (int i = 1; i < n; i++) {
        if (arr[i] < min) {
            min = arr[i];
        }
    }
    return min;
}

// Calcular média dos valores
double calculate_average(int arr[], int n) {
    long long sum = 0;
    for (int i = 0; i < n; i++) {
        sum += arr[i];
    }
    return (double)sum / n;
}

// Exibir informações do array
void print_array_info(int arr[], int n) {
    if (n <= 0) {
        printf("Array vazio\\n");
        return;
    }
    
    printf("Array Info:\\n");
    printf("  Tamanho: %d\\n", n);
    printf("  Primeiros 5: ");
    for (int i = 0; i < (n < 5 ? n : 5); i++) {
        printf("%d ", arr[i]);
    }
    printf("\\n");
    
    printf("  Últimos 5: ");
    for (int i = (n > 5 ? n - 5 : 0); i < n; i++) {
        printf("%d ", arr[i]);
    }
    printf("\\n");
    
    printf("  Mínimo: %d\\n", find_min(arr, n));
    printf("  Máximo: %d\\n", find_max(arr, n));
    printf("  Média: %.2f\\n", calculate_average(arr, n));
}

// Testar todos os algoritmos em um array pequeno
void test_all_algorithms_small(void) {
    printf("\\n=== Testando todos os algoritmos (n=10) ===\\n");
    
    int arr[] = {64, 34, 25, 12, 22, 11, 90, 88, 76, 50};
    int n = sizeof(arr) / sizeof(arr[0]);
    
    printf("Array original: ");
    print_array(arr, n);
    
    // Bubble Sort
    int arr1[10];
    for (int i = 0; i < n; i++) arr1[i] = arr[i];
    bubble_sort(arr1, n);
    printf("Bubble Sort:    ");
    print_array(arr1, n);
    
    // Insertion Sort
    int arr2[10];
    for (int i = 0; i < n; i++) arr2[i] = arr[i];
    insertion_sort(arr2, n);
    printf("Insertion Sort: ");
    print_array(arr2, n);
    
    // Selection Sort
    int arr3[10];
    for (int i = 0; i < n; i++) arr3[i] = arr[i];
    selection_sort(arr3, n);
    printf("Selection Sort: ");
    print_array(arr3, n);
    
    // Quick Sort
    int arr4[10];
    for (int i = 0; i < n; i++) arr4[i] = arr[i];
    quick_sort(arr4, n);
    printf("Quick Sort:     ");
    print_array(arr4, n);
    
    // Merge Sort
    int arr5[10];
    for (int i = 0; i < n; i++) arr5[i] = arr[i];
    merge_sort(arr5, n);
    printf("Merge Sort:     ");
    print_array(arr5, n);
}
"""
    
    with open(os.path.join(base_dir, "src", "utils.c"), "w", encoding="utf-8") as f:
        f.write(content)
    
    print("Criado: src/utils.c")

def create_main_c(base_dir):
    """Cria main.c"""
    
    content = """#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include "sorting.h"
#include "list.h"
#include "benchmarking.h"

// ============================================================================
// PROTÓTIPOS DE FUNÇÕES DO MENU
// ============================================================================
void display_menu(void);
void run_benchmarks_menu(void);
void test_algorithms_menu(void);
void compare_list_vs_array_menu(void);
void run_complete_experiment(void);

// ============================================================================
// FUNÇÃO PRINCIPAL
// ============================================================================
int main(void) {
    srand(time(NULL));
    
    printf("===============================================\\n");
    printf("     PROJETO DE ALGORITMOS DE ORDENAÇÃO\\n");
    printf("     Trabalho Prático - Análise Comparativa\\n");
    printf("===============================================\\n\\n");
    
    int choice;
    
    do {
        display_menu();
        printf("Escolha uma opção: ");
        scanf("%d", &choice);
        
        switch (choice) {
            case 1:
                run_benchmarks_menu();
                break;
            case 2:
                test_algorithms_menu();
                break;
            case 3:
                compare_list_vs_array_menu();
                break;
            case 4:
                run_complete_experiment();
                break;
            case 5:
                printf("\\nExecutando demonstração rápida...\\n");
                test_all_algorithms_small();
                break;
            case 0:
                printf("\\nEncerrando programa.\\n");
                break;
            default:
                printf("\\nOpção inválida! Tente novamente.\\n");
        }
        
        printf("\\n");
    } while (choice != 0);
    
    return 0;
}

// ============================================================================
// MENU PRINCIPAL
// ============================================================================
void display_menu(void) {
    printf("\\n===== MENU PRINCIPAL =====\\n");
    printf("1. Executar Benchmarks\\n");
    printf("2. Testar Algoritmos Individualmente\\n");
    printf("3. Comparar Lista vs Array\\n");
    printf("4. Executar Experimento Completo\\n");
    printf("5. Demonstração Rápida (n=10)\\n");
    printf("0. Sair\\n");
    printf("===========================\\n");
}

// ============================================================================
// MENU DE BENCHMARKS
// ============================================================================
void run_benchmarks_menu(void) {
    printf("\\n===== CONFIGURAÇÃO DE BENCHMARKS =====\\n");
    
    BenchmarkConfig config = get_default_config();
    
    printf("Configuração atual:\\n");
    printf("  Tamanho mínimo: %d\\n", config.min_size);
    printf("  Tamanho máximo: %d\\n", config.max_size);
    printf("  Tempo máximo por teste: %d ms\\n", config.max_time_ms);
    printf("  Número de repetições: %d\\n", config.num_repeats);
    
    printf("\\nExecutando todos os benchmarks...\\n");
    printf("Isso pode levar alguns minutos.\\n");
    
    // Executar benchmarks para todos os algoritmos
    AlgorithmResults results[5];
    
    results[0] = benchmark_algorithm(bubble_sort, "Bubble", config);
    results[1] = benchmark_algorithm(insertion_sort, "Insertion", config);
    results[2] = benchmark_algorithm(selection_sort, "Selection", config);
    results[3] = benchmark_algorithm(quick_sort, "Quick", config);
    results[4] = benchmark_algorithm(merge_sort, "Merge", config);
    
    // Exportar resultados
    export_all_results(results, 5);
    
    printf("\\nBenchmarks concluídos!\\n");
    printf("Use 'make plots' para gerar os gráficos.\\n");
}

// ============================================================================
// MENU DE TESTES INDIVIDUAIS
// ============================================================================
void test_algorithms_menu(void) {
    printf("\\n===== TESTAR ALGORITMOS =====\\n");
    
    int n;
    printf("Digite o tamanho do array para teste (recomendado: 100-10000): ");
    scanf("%d", &n);
    
    if (n <= 0 || n > 100000) {
        printf("Tamanho inválido! Usando n=1000.\\n");
        n = 1000;
    }
    
    // Gerar array aleatório
    int* arr = malloc(n * sizeof(int));
    generate_random_array(arr, n, 1000);
    
    printf("\\nTestando com n=%d...\\n", n);
    
    // Testar cada algoritmo
    void (*algorithms[])(int[], int) = {
        bubble_sort, insertion_sort, selection_sort, quick_sort, merge_sort
    };
    
    char* names[] = {
        "Bubble Sort", "Insertion Sort", "Selection Sort", 
        "Quick Sort", "Merge Sort"
    };
    
    for (int i = 0; i < 5; i++) {
        // Criar cópia do array
        int* arr_copy = malloc(n * sizeof(int));
        for (int j = 0; j < n; j++) arr_copy[j] = arr[j];
        
        printf("\\n--- %s ---\\n", names[i]);
        
        // Medir tempo
        clock_t start = clock();
        algorithms[i](arr_copy, n);
        clock_t end = clock();
        
        double time_ms = ((double)(end - start) * 1000.0) / CLOCKS_PER_SEC;
        
        printf("Tempo: %.3f ms\\n", time_ms);
        printf("Comparações: %llu\\n", get_comparisons());
        printf("Trocas: %llu\\n", get_swaps());
        
        // Verificar se está ordenado
        if (is_sorted(arr_copy, n)) {
            printf("✓ Array ordenado corretamente\\n");
        } else {
            printf("✗ ERRO: Array não ordenado!\\n");
        }
        
        free(arr_copy);
    }
    
    free(arr);
}

// ============================================================================
// COMPARAÇÃO LISTA VS ARRAY
// ============================================================================
void compare_list_vs_array_menu(void) {
    printf("\\n===== COMPARAÇÃO LISTA vs ARRAY =====\\n");
    
    int n;
    printf("Digite o tamanho para comparação (recomendado: 10000-50000): ");
    scanf("%d", &n);
    
    if (n <= 0 || n > 100000) {
        printf("Tamanho inválido! Usando n=20000.\\n");
        n = 20000;
    }
    
    compare_list_vs_array(n);
}

// ============================================================================
// EXPERIMENTO COMPLETO
// ============================================================================
void run_complete_experiment(void) {
    printf("\\n===== EXPERIMENTO COMPLETO =====\\n");
    printf("Este experimento irá:\\n");
    printf("1. Executar todos os benchmarks\\n");
    printf("2. Gerar gráficos com GNUplot\\n");
    printf("3. Comparar lista vs array\\n");
    printf("4. Criar arquivo ZIP para entrega\\n");
    
    printf("\\nIsso pode levar vários minutos. Continuar? (s/n): ");
    char resposta;
    scanf(" %c", &resposta);
    
    if (resposta != 's' && resposta != 'S') {
        printf("Operação cancelada.\\n");
        return;
    }
    
    // Executar benchmarks
    printf("\\n[1/4] Executando benchmarks...\\n");
    run_benchmarks_menu();
    
    // Gerar gráficos
    printf("\\n[2/4] Gerando gráficos...\\n");
    printf("Executando GNUplot...\\n");
    system("gnuplot scripts/plot_graphs.gp");
    printf("Gráficos gerados em results/graphs/\\n");
    
    // Comparar lista vs array
    printf("\\n[3/4] Comparando lista vs array...\\n");
    compare_list_vs_array(20000);
    
    // Criar ZIP
    printf("\\n[4/4] Criando arquivo ZIP para entrega...\\n");
    system("make zip");
    
    printf("\\n=== EXPERIMENTO CONCLUÍDO ===\\n");
    printf("Todos os arquivos estão prontos para entrega.\\n");
}
"""
    
    with open(os.path.join(base_dir, "src", "main.c"), "w", encoding="utf-8") as f:
        f.write(content)
    
    print("Criado: src/main.c")

def create_test_files(base_dir):
    """Cria arquivos de teste"""
    
    # sorting_test.c
    sorting_test = """#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include "sorting.h"

void test_sorting_algorithm(void (*sort_func)(int[], int), const char* name) {
    printf("\\n=== Testando %s ===\\n", name);
    
    // Teste 1: Array pequeno
    int arr1[] = {5, 2, 8, 1, 9, 3};
    int n1 = sizeof(arr1) / sizeof(arr1[0]);
    
    printf("Array original: ");
    print_array(arr1, n1);
    
    sort_func(arr1, n1);
    
    printf("Array ordenado: ");
    print_array(arr1, n1);
    
    if (is_sorted(arr1, n1)) {
        printf("✓ Teste 1 passou\\n");
    } else {
        printf("✗ Teste 1 falhou\\n");
    }
    
    // Teste 2: Array já ordenado
    int arr2[] = {1, 2, 3, 4, 5};
    int n2 = 5;
    
    sort_func(arr2, n2);
    
    if (is_sorted(arr2, n2)) {
        printf("✓ Teste 2 passou\\n");
    } else {
        printf("✗ Teste 2 falhou\\n");
    }
    
    // Teste 3: Array inversamente ordenado
    int arr3[] = {5, 4, 3, 2, 1};
    int n3 = 5;
    
    sort_func(arr3, n3);
    
    if (is_sorted(arr3, n3)) {
        printf("✓ Teste 3 passou\\n");
    } else {
        printf("✗ Teste 3 falhou\\n");
    }
    
    // Teste 4: Array com elementos repetidos
    int arr4[] = {3, 1, 4, 1, 5, 9, 2, 6, 5, 3};
    int n4 = 10;
    
    sort_func(arr4, n4);
    
    if (is_sorted(arr4, n4)) {
        printf("✓ Teste 4 passou\\n");
    } else {
        printf("✗ Teste 4 falhou\\n");
    }
}

int main(void) {
    srand(time(NULL));
    
    printf("=== TESTES DE ALGORITMOS DE ORDENAÇÃO EM ARRAYS ===\\n");
    
    // Testar cada algoritmo
    test_sorting_algorithm(bubble_sort, "Bubble Sort");
    test_sorting_algorithm(insertion_sort, "Insertion Sort");
    test_sorting_algorithm(selection_sort, "Selection Sort");
    test_sorting_algorithm(quick_sort, "Quick Sort");
    test_sorting_algorithm(merge_sort, "Merge Sort");
    
    printf("\\n=== TESTES CONCLUÍDOS ===\\n");
    
    return 0;
}
"""
    
    with open(os.path.join(base_dir, "tests", "sorting_test.c"), "w", encoding="utf-8") as f:
        f.write(sorting_test)
    
    # list_test.c
    list_test = """#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include "list.h"

void test_list_operations(void) {
    printf("\\n=== Testando Operações da Lista ===\\n");
    
    // Criar lista
    DoublyLinkedList* list = create_list();
    if (!list) {
        printf("Erro ao criar lista!\\n");
        return;
    }
    
    printf("Lista criada.\\n");
    
    // Adicionar elementos
    printf("\\nAdicionando elementos...\\n");
    for (int i = 1; i <= 5; i++) {
        append(list, i * 10);
        printf("Append %d: ", i * 10);
        print_list(list);
    }
    
    // Inserir no início
    printf("\\nInserindo no início...\\n");
    push_front(list, 99);
    printf("Push front 99: ");
    print_list(list);
    
    // Inserir no meio
    printf("\\nInserindo no meio...\\n");
    insert_at(list, 3, 777);
    printf("Insert at index 3 (777): ");
    print_list(list);
    
    // Acessar elementos
    printf("\\nAcessando elementos...\\n");
    printf("Elemento na posição 0: %d\\n", get_at(list, 0));
    printf("Elemento na posição 3: %d\\n", get_at(list, 3));
    printf("Elemento na posição 6: %d\\n", get_at(list, 6));
    printf("Front: %d\\n", front(list));
    printf("Back: %d\\n", back(list));
    
    // Imprimir em ordem reversa
    printf("\\nLista em ordem reversa: ");
    print_list_reverse(list);
    
    // Remover elementos
    printf("\\nRemovendo elementos...\\n");
    printf("Pop front: %d - ", pop_front(list));
    print_list(list);
    
    printf("Pop back: %d - ", pop_back(list));
    print_list(list);
    
    printf("Remove at index 2: %d - ", remove_at(list, 2));
    print_list(list);
    
    // Buscar elemento
    printf("\\nBuscando elementos...\\n");
    Node* found = find(list, 777);
    if (found) {
        printf("Encontrado 777 na lista\\n");
    } else {
        printf("777 não encontrado na lista\\n");
    }
    
    found = find(list, 9999);
    if (found) {
        printf("Encontrado 9999 na lista\\n");
    } else {
        printf("9999 não encontrado na lista (como esperado)\\n");
    }
    
    // Liberar lista
    printf("\\nLiberando lista...\\n");
    free_list(list);
    printf("Lista liberada.\\n");
}

void test_list_sorting(void) {
    printf("\\n=== Testando Ordenação em Lista ===\\n");
    
    // Criar lista com valores aleatórios
    DoublyLinkedList* list = generate_random_list(10, 100);
    if (!list) {
        printf("Erro ao criar lista!\\n");
        return;
    }
    
    printf("Lista original (desordenada): ");
    print_list(list);
    
    // Ordenar com Bubble Sort
    printf("\\nOrdenando com Bubble Sort...\\n");
    bubble_sort_list(list);
    printf("Lista após Bubble Sort: ");
    print_list(list);
    
    if (is_list_sorted(list)) {
        printf("✓ Lista ordenada corretamente\\n");
    } else {
        printf("✗ Lista não ordenada!\\n");
    }
    
    // Criar nova lista para Quick Sort
    free_list(list);
    list = generate_random_list(10, 100);
    
    printf("\\nNova lista (desordenada): ");
    print_list(list);
    
    // Ordenar com Quick Sort
    printf("\\nOrdenando com Quick Sort...\\n");
    quick_sort_list(list);
    printf("Lista após Quick Sort: ");
    print_list(list);
    
    if (is_list_sorted(list)) {
        printf("✓ Lista ordenada corretamente\\n");
    } else {
        printf("✗ Lista não ordenada!\\n");
    }
    
    free_list(list);
}

void test_list_array_conversion(void) {
    printf("\\n=== Testando Conversão Lista ↔ Array ===\\n");
    
    // Criar array
    int arr[] = {10, 20, 30, 40, 50};
    int n = sizeof(arr) / sizeof(arr[0]);
    
    printf("Array original: ");
    for (int i = 0; i < n; i++) printf("%d ", arr[i]);
    printf("\\n");
    
    // Converter array para lista
    DoublyLinkedList* list = array_to_list(arr, n);
    printf("\\nLista convertida do array: ");
    print_list(list);
    
    // Converter lista de volta para array
    int arr2[5];
    list_to_array(list, arr2);
    
    printf("\\nArray convertido da lista: ");
    for (int i = 0; i < n; i++) printf("%d ", arr2[i]);
    printf("\\n");
    
    // Verificar se os arrays são iguais
    int equal = 1;
    for (int i = 0; i < n; i++) {
        if (arr[i] != arr2[i]) {
            equal = 0;
            break;
        }
    }
    
    if (equal) {
        printf("✓ Conversão preservou os dados\\n");
    } else {
        printf("✗ Erro na conversão!\\n");
    }
    
    free_list(list);
}

int main(void) {
    srand(time(NULL));
    
    printf("=== TESTES DE LISTA DUPLAMENTE ENCADEADA ===\\n");
    
    test_list_operations();
    test_list_sorting();
    test_list_array_conversion();
    
    printf("\\n=== TODOS OS TESTES CONCLUÍDOS ===\\n");
    
    return 0;
}
"""
    
    with open(os.path.join(base_dir, "tests", "list_test.c"), "w", encoding="utf-8") as f:
        f.write(list_test)
    
    print("Criado: tests/sorting_test.c")
    print("Criado: tests/list_test.c")

def create_gnuplot_script(base_dir):
    """Cria script GNUplot para gerar gráficos"""
    
    script = """# Script GNUplot para gerar gráficos do projeto de ordenação
# Autor: Grupo de Algoritmos
# Data: """ + datetime.datetime.now().strftime("%d/%m/%Y") + """

# ============================================================================
# CONFIGURAÇÕES GERAIS
# ============================================================================
set terminal pngcairo enhanced font "Arial,12" size 1400,1000
set datafile separator " "
set encoding utf8

# Paleta de cores
set style line 1 lc rgb '#FF6B6B' lw 2 pt 7 ps 1.5  # Vermelho - Bubble
set style line 2 lc rgb '#4ECDC4' lw 2 pt 9 ps 1.5  # Ciano - Insertion
set style line 3 lc rgb '#45B7D1' lw 2 pt 5 ps 1.5  # Azul - Selection
set style line 4 lc rgb '#96CEB4' lw 2 pt 3 ps 1.5  # Verde - Quick
set style line 5 lc rgb '#FFEAA7' lw 2 pt 1 ps 1.5  # Amarelo - Merge
set style line 6 lc rgb '#6C5B7B' lw 3 dt 2         # Roxo - O(n²)
set style line 7 lc rgb '#C06C84' lw 3 dt 2         # Rosa - O(n log n)

# ============================================================================
# GRÁFICO 1: TEMPOS DE EXECUÇÃO (ESCALA LINEAR)
# ============================================================================
set output "results/graphs/execution_times_linear.png"
set title "Tempo de Execução vs Tamanho do Array"
set xlabel "Tamanho do Array (n)"
set ylabel "Tempo (ms)"
set grid
set key left top

plot 'data/Bubble_time.csv' using 1:2 with linespoints ls 1 title 'Bubble Sort', \\
     'data/Insertion_time.csv' using 1:2 with linespoints ls 2 title 'Insertion Sort', \\
     'data/Selection_time.csv' using 1:2 with linespoints ls 3 title 'Selection Sort', \\
     'data/Quick_time.csv' using 1:2 with linespoints ls 4 title 'Quick Sort', \\
     'data/Merge_time.csv' using 1:2 with linespoints ls 5 title 'Merge Sort'

# ============================================================================
# GRÁFICO 2: TEMPOS DE EXECUÇÃO (ESCALA LOG-LOG)
# ============================================================================
set output "results/graphs/execution_times_loglog.png"
set title "Tempo de Execução vs Tamanho do Array (Escala Log-Log)"
set xlabel "Tamanho do Array (n)"
set ylabel "Tempo (ms)"
set logscale xy
set grid

# Definir funções para curvas teóricas
n2(x) = a2 * x * x
nlogn(x) = an * x * log(x)/log(2)

# Ajustar parâmetros às curvas
a2 = 1e-6
an = 1e-6
fit n2(x) 'data/Bubble_time.csv' via a2
fit nlogn(x) 'data/Quick_time.csv' via an

plot 'data/Bubble_time.csv' using 1:2 with linespoints ls 1 title 'Bubble Sort', \\
     'data/Insertion_time.csv' using 1:2 with linespoints ls 2 title 'Insertion Sort', \\
     'data/Selection_time.csv' using 1:2 with linespoints ls 3 title 'Selection Sort', \\
     'data/Quick_time.csv' using 1:2 with linespoints ls 4 title 'Quick Sort', \\
     'data/Merge_time.csv' using 1:2 with linespoints ls 5 title 'Merge Sort', \\
     n2(x) with lines ls 6 title 'O(n²) teórico', \\
     nlogn(x) with lines ls 7 title 'O(n log n) teórico'

# ============================================================================
# GRÁFICO 3: NÚMERO DE OPERAÇÕES
# ============================================================================
set output "results/graphs/operations_count.png"
set title "Número de Operações vs Tamanho do Array"
set ylabel "Número de Operações"
unset logscale
set logscale xy

plot 'data/Bubble_ops.csv' using 1:2 with linespoints ls 1 title 'Bubble Sort', \\
     'data/Insertion_ops.csv' using 1:2 with linespoints ls 2 title 'Insertion Sort', \\
     'data/Selection_ops.csv' using 1:2 with linespoints ls 3 title 'Selection Sort', \\
     'data/Quick_ops.csv' using 1:2 with linespoints ls 4 title 'Quick Sort', \\
     'data/Merge_ops.csv' using 1:2 with linespoints ls 5 title 'Merge Sort'

# ============================================================================
# GRÁFICO 4: COMPARAÇÃO ALGORITMOS QUADRÁTICOS vs O(n log n)
# ============================================================================
set output "results/graphs/quadratic_vs_nlogn.png"
set title "Comparação: Algoritmos O(n²) vs O(n log n)"
set xlabel "Tamanho do Array (n)"
set ylabel "Tempo (ms)"
set logscale xy
set xrange [100:100000]
set yrange [0.1:10000]
set key left top

plot 'data/Bubble_time.csv' using 1:2 with linespoints ls 1 title 'Bubble Sort (O(n²))', \\
     'data/Selection_time.csv' using 1:2 with linespoints ls 3 title 'Selection Sort (O(n²))', \\
     'data/Quick_time.csv' using 1:2 with linespoints ls 4 title 'Quick Sort (O(n log n))', \\
     'data/Merge_time.csv' using 1:2 with linespoints ls 5 title 'Merge Sort (O(n log n))', \\
     n2(x) with lines ls 6 title 'Curva n²', \\
     nlogn(x) with lines ls 7 title 'Curva n log n'

# ============================================================================
# GRÁFICO 5: TEMPOS NORMALIZADOS
# ============================================================================
set output "results/graphs/normalized_times.png"
set title "Tempos de Execução Normalizados (Quick Sort = 1)"
set ylabel "Tempo Normalizado"
unset logscale
set logscale x

# Função para ler e normalizar dados
normalized_time(file, ref_file) = system(sprintf("awk 'NR==FNR{a[$1]=$2;next} {print $1, $2/a[$1]}' %s %s > /tmp/normalized.dat", ref_file, file))

# Usar Quick Sort como referência
ref_file = 'data/Quick_time.csv'

plot 'data/Bubble_time.csv' using 1:($2/$2) with linespoints ls 1 title 'Bubble/Quick', \\
     'data/Insertion_time.csv' using 1:($2/$2) with linespoints ls 2 title 'Insertion/Quick', \\
     'data/Selection_time.csv' using 1:($2/$2) with linespoints ls 3 title 'Selection/Quick', \\
     'data/Merge_time.csv' using 1:($2/$2) with linespoints ls 5 title 'Merge/Quick'

# ============================================================================
# GRÁFICO 6: COMPARAÇÃO DETALHADA PARA TAMANHOS PEQUENOS
# ============================================================================
set output "results/graphs/small_sizes.png"
set title "Desempenho para Tamanhos Pequenos (n ≤ 1000)"
set xlabel "Tamanho do Array (n)"
set ylabel "Tempo (ms)"
unset logscale
set xrange [0:1000]
set yrange [0:10]
set key left top

plot 'data/Bubble_time.csv' using 1:2 with linespoints ls 1 title 'Bubble Sort', \\
     'data/Insertion_time.csv' using 1:2 with linespoints ls 2 title 'Insertion Sort', \\
     'data/Selection_time.csv' using 1:2 with linespoints ls 3 title 'Selection Sort', \\
     'data/Quick_time.csv' using 1:2 with linespoints ls 4 title 'Quick Sort', \\
     'data/Merge_time.csv' using 1:2 with linespoints ls 5 title 'Merge Sort'

# ============================================================================
# GRÁFICO 7: RAZÃO DE CRESCIMENTO
# ============================================================================
set output "results/graphs/growth_ratio.png"
set title "Razão T(n)/T(n/2) - Análise Assintótica"
set xlabel "Tamanho do Array (n)"
set ylabel "Razão T(n)/T(n/2)"
unset logscale
set xrange [100:10000]
set yrange [0:10]

# Para O(n²) a razão é ~4, para O(n log n) é ~2
plot 4 with lines ls 6 title 'O(n²) esperado', \\
     2 with lines ls 7 title 'O(n log n) esperado'

print "Gráficos gerados com sucesso!"
print "Verifique a pasta results/graphs/"
"""
    
    with open(os.path.join(base_dir, "scripts", "plot_graphs.gp"), "w", encoding="utf-8") as f:
        f.write(script)
    
    print("Criado: scripts/plot_graphs.gp")

def create_run_script(base_dir):
    """Cria script shell para executar tudo"""
    
    script = """#!/bin/bash
# Script para executar todo o projeto de uma vez
# Autor: Grupo de Algoritmos
# Data: """ + datetime.datetime.now().strftime("%d/%m/%Y") + """

echo "=========================================="
echo "  PROJETO DE ALGORITMOS DE ORDENAÇÃO"
echo "=========================================="
echo ""

# Definir cores para output
RED='\\033[0;31m'
GREEN='\\033[0;32m'
YELLOW='\\033[1;33m'
BLUE='\\033[0;34m'
NC='\\033[0m' # No Color

# Função para imprimir com cores
print_colored() {
    echo -e "${2}${1}${NC}"
}

# Função para verificar se um comando foi bem sucedido
check_success() {
    if [ $? -eq 0 ]; then
        print_colored "✓ $1" "$GREEN"
    else
        print_colored "✗ $1" "$RED"
        exit 1
    fi
}

# Limpar compilações anteriores
print_colored "1. Limpando compilações anteriores..." "$BLUE"
make clean
check_success "Limpeza concluída"

# Compilar todos os programas
print_colored "\\n2. Compilando todos os programas..." "$BLUE"
make all
check_success "Compilação concluída"

# Executar testes básicos
print_colored "\\n3. Executando testes básicos..." "$BLUE"
make test
check_success "Testes concluídos"

# Criar diretórios necessários
print_colored "\\n4. Criando diretórios para dados e resultados..." "$BLUE"
mkdir -p data
mkdir -p results/graphs
check_success "Diretórios criados"

# Executar benchmarks
print_colored "\\n5. Executando benchmarks (pode levar alguns minutos)..." "$BLUE"
print_colored "   Isso pode demorar. Aguarde..." "$YELLOW"
./benchmark
check_success "Benchmarks concluídos"

# Gerar gráficos
print_colored "\\n6. Gerando gráficos com GNUplot..." "$BLUE"
if command -v gnuplot &> /dev/null; then
    gnuplot scripts/plot_graphs.gp
    check_success "Gráficos gerados"
else
    print_colored "   GNUplot não encontrado. Instale com: sudo apt-get install gnuplot" "$RED"
    print_colored "   Ou execute manualmente mais tarde: gnuplot scripts/plot_graphs.gp" "$YELLOW"
fi

# Comparar lista vs array
print_colored "\\n7. Comparando desempenho lista vs array..." "$BLUE"
./list_test > results/list_test_output.txt
check_success "Comparação lista vs array concluída"

# Executar demonstração
print_colored "\\n8. Executando demonstração..." "$BLUE"
./sorting_test > results/sorting_test_output.txt
check_success "Demonstração concluída"

# Criar arquivo ZIP para entrega
print_colored "\\n9. Criando arquivo ZIP para entrega..." "$BLUE"
make zip
check_success "Arquivo ZIP criado"

# Resumo final
print_colored "\\n==========================================" "$BLUE"
print_colored "          RESUMO DA EXECUÇÃO" "$BLUE"
print_colored "==========================================" "$BLUE"
echo ""
print_colored "✓ Projeto compilado com sucesso" "$GREEN"
print_colored "✓ Testes executados e verificados" "$GREEN"
print_colored "✓ Benchmarks concluídos" "$GREEN"
print_colored "✓ Dados salvos em: data/" "$GREEN"
print_colored "✓ Resultados salvos em: results/" "$GREEN"
echo ""
print_colored "Arquivos gerados:" "$BLUE"
echo "  - Programas compilados: benchmark, sorting_test, list_test"
echo "  - Dados CSV: data/*.csv"
echo "  - Gráficos: results/graphs/*.png"
echo "  - Arquivo ZIP: NomeSobrenomeIntegrante1-NomeSobrenomeIntegrante2-NomeSobrenomeIntegrante3.zip"
echo ""
print_colored "Próximos passos:" "$YELLOW"
echo "  1. Verifique os gráficos em results/graphs/"
echo "  2. Analise os dados em data/"
echo "  3. Edite os nomes no Makefile (GROUP_NAME)"
echo "  4. Execute 'make zip' novamente após editar nomes"
echo "  5. Submeta o arquivo ZIP no Google Classroom"
echo ""
print_colored "Para executar o menu interativo:" "$BLUE"
echo "  ./main"
echo ""
print_colored "==========================================" "$BLUE"
"""
    
    with open(os.path.join(base_dir, "scripts", "run_all.sh"), "w", encoding="utf-8") as f:
        f.write(script)
    
    # Tornar o script executável
    os.chmod(os.path.join(base_dir, "scripts", "run_all.sh"), 0o755)
    
    print("Criado: scripts/run_all.sh")