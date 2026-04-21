import heapq

class Graph:
    def __init__(self):
        self.vertices = {}

    def add_vertex(self, name):
        if name not in self.vertices:
            self.vertices[name] = {}

    def add_edge(self, from_vertex, to_vertex, weight):
        self.add_vertex(from_vertex)
        self.add_vertex(to_vertex)
        self.vertices[from_vertex][to_vertex] = weight
        self.vertices[to_vertex][from_vertex] = weight

    def shortest_path(self, start, end):
        min_heap = []
        heapq.heappush(min_heap, (0, start))
        
        visited = set()
        distances = {vertex: float('inf') for vertex in self.vertices}
        distances[start] = 0

        while min_heap:
            current_distance, current_vertex = heapq.heappop(min_heap)

            if current_vertex in visited:
                continue
            visited.add(current_vertex)

            for neighbor, weight in self.vertices[current_vertex].items():
                distance = current_distance + weight

                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    heapq.heappush(min_heap, (distance, neighbor))

        return distances[end]


# Main Program
if __name__ == "__main__":
    graph = Graph()
    graph.add_edge("New York", "Los Angeles", 2448)
    graph.add_edge("New York", "Chicago", 792)
    graph.add_edge("Los Angeles", "Chicago", 2015)
    graph.add_edge("Los Angeles", "Houston", 1544)
    graph.add_edge("Chicago", "Houston", 1086)
    graph.add_edge("Chicago", "San Francisco", 2139)
    graph.add_edge("Houston", "San Francisco", 1590)

    start = "Chicago"
    end = "San Francisco"
    
    shortest_distance = graph.shortest_path(start, end)

    print(f"Hi Shashank the shortest distance from {start} to {end} is: {shortest_distance} miles")
