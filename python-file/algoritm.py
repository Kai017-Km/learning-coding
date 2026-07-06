# import random
# import string

# def binary_search(list, item):
#     low = 0
#     high = len(list)-1

#     while low <= high:
#         print(1)
#         mid = (low + high) // 2
#         guess = list[mid]
#         if guess == item:
#             return mid
#         if guess > item:
#             high = mid - 1
#         else:
#             low = mid + 1
#     return None


# my_list = [int(i) for i in range(101)]
# print(binary_search(my_list, 7))

# letters = string.ascii_lowercase
# names = [''.join(random.choice(letters) for i in range(5)) for i in range(128)]
# print(names)


# def Smallest(arr):
#     smallest = arr[0]
#     smallest_index = 0
#     for i in range(1, len(arr)):
#         if arr[i] < smallest:
#             smallest = arr[i]
#             smallest_index = i
#     return smallest_index


# def selectionSort(arr):
#     newArr = []
#     for i in range(len(arr)):
#         smallest = Smallest(arr)
#         newArr.append(arr.pop(smallest))
#     return newArr


# print(selectionSort([55, 34, 1, 900, 3, 6, 2, 10]))


# def quicksort(array):
#     if len(array) < 2:
#         return array
#     else:
#         pivot = array[0]
#         less = [i for i in array[1:] if i <= pivot]

#         greater = [i for i in array[1:] if i > pivot]

#         return quicksort(less) + [pivot] + quicksort(greater)


# print(quicksort([10, 5, 2, 3]))

# voted = {}


# def check_voter(name):
#     if voted.get(name):
#         print("kick them out!")
#     else:
#         voted[name] = True
#         print("let them vote!")


# from collections import deque
# graph = {}
# graph["you"] = ["alice", "bob", "claire"]
# graph["bob"] = ["anuj", "peggy"]
# graph["alice"] = ["peggy"]
# graph["claire"] = ["thom", "jonny"]
# graph["anuj"] = []
# graph["peggy"] = []
# graph["thom"] = []
# graph["jonny"] = []


# def search(name):
#     from collections import deque

#     search_queue = deque()
#     search_queue += graph[name]
#     searched = []
#     while search_queue:
#         person = search_queue.popleft()
#         if not person in searched:
#             if person_is_seller(person):
#                 print(person + " is a mango seller!")
#                 return True
#             else:
#                 search_queue += graph[person]
#                 searched.append(person)
#                 print(person + " this is not a mango seller! ")
#     return False


# def person_is_seller(name):
#     return name[-1] == 'm'


# search("you")

# graph = {}
# graph["start"] = {}
# graph["start"]["a"] = 6
# graph["start"]["b"] = 2
# graph["a"] = {}
# graph["a"]["fin"] = 1
# graph["b"] = {}
# graph["b"]["a"] = 3
# graph["b"]["fin"] = 5
# graph["fin"] = {}
# infinity = float('inf')
# costs = {}
# costs["a"] = 6
# costs["b"] = 2
# costs["fin"] = infinity
# parents = {}
# parents["a"] = "start"
# parents["b"] = "start"
# parents["fin"] = None
# processed = []


# def find_lowest_cost_node(costs_table):
#     lowest_cost = float("inf")
#     lowest_cost_node = None
#     for graph_node in costs_table:
#         node_cost = costs_table[graph_node]
#         if node_cost < lowest_cost and graph_node not in processed:
#             lowest_cost = node_cost
#             lowest_cost_node = graph_node
#     return lowest_cost_node


# node = find_lowest_cost_node(costs)
# while node is not None:
#     cost = costs[node]
#     neighbors = graph[node]
#     for n in neighbors.keys():
#         new_cost = cost + neighbors[n]
#         if costs[n] > new_cost:
#             costs[n] = new_cost
#             parents[n] = node
#     processed.append(node)
#     node = find_lowest_cost_node(costs)
# print(costs)

states_needed = set(["mt", "wa", "or", "id", "nv", "ut", "ca", "az"])
stations = {}
stations["kone"] = set(["id", "nv", "ut"])
stations["ktwo"] = set(["wa", "id", "mt"])
stations["kthree"] = set(["or", "nv", "ca"])
stations["kfour"] = set(["nv", "ut"])
stations["kfive"] = set(["ca", "az"])
final_stations = set()
while states_needed:
    best_station = None
    states_covered = set()
    for station, states in stations.items():
        covered = states_needed & states
        if len(covered) > len(states_covered):
            best_station = station
            states_covered = covered
        print(best_station, states_covered, covered)
        print("hhh", states_needed)
    states_needed -= states_covered
    final_stations.add(best_station)
