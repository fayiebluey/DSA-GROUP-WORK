from collections import deque
import heapq
import time


class FriendGraph:
    def __init__(self):
        self.graph = {}
        self.history = []  # Stack for undo operations

    # -----------------------------
    # HASH TABLE + GRAPH OPERATIONS
    # -----------------------------
    def add_user(self, user):
        if user not in self.graph:
            self.graph[user] = set()

    def add_friendship(self, user1, user2):
        self.add_user(user1)
        self.add_user(user2)

        self.graph[user1].add(user2)
        self.graph[user2].add(user1)

    # -----------------------------
    # STACK OPERATIONS
    # -----------------------------
    def add_friendship_with_history(self, user1, user2):
        self.add_friendship(user1, user2)

        self.history.append((user1, user2))

        print(f"Friendship added: {user1} <-> {user2}")

    def remove_friendship(self, user1, user2):
        if user1 in self.graph:
            self.graph[user1].discard(user2)

        if user2 in self.graph:
            self.graph[user2].discard(user1)

    def undo_last_action(self):
        if not self.history:
            print("Nothing to undo!")
            return

        user1, user2 = self.history.pop()

        self.remove_friendship(user1, user2)

        print(f"Undo successful: {user1} <-> {user2} removed")

    # -----------------------------
    # DISPLAY NETWORK
    # -----------------------------
    def show_network(self):
        print("\n=== SOCIAL NETWORK ===")

        for user, friends in self.graph.items():
            print(f"{user}: {list(friends)}")

    # -----------------------------
    # FRIEND RECOMMENDATION
    # -----------------------------
    def recommend_friends(self, user):
        if user not in self.graph:
            return []

        recommendations = {}

        for friend in self.graph[user]:
            for mutual in self.graph[friend]:

                if mutual == user:
                    continue

                if mutual in self.graph[user]:
                    continue

                recommendations[mutual] = (
                    recommendations.get(mutual, 0) + 1
                )

        return sorted(
            recommendations.items(),
            key=lambda x: x[1],
            reverse=True
        )

    # -----------------------------
    # HEAP / PRIORITY QUEUE
    # -----------------------------
    def recommend_friends_heap(self, user):
        if user not in self.graph:
            return []

        recommendations = {}

        for friend in self.graph[user]:
            for mutual in self.graph[friend]:

                if mutual == user:
                    continue

                if mutual in self.graph[user]:
                    continue

                recommendations[mutual] = (
                    recommendations.get(mutual, 0) + 1
                )

        heap = []

        for person, count in recommendations.items():
            heapq.heappush(heap, (-count, person))

        result = []

        while heap:
            count, person = heapq.heappop(heap)
            result.append((person, -count))

        return result

    # -----------------------------
    # BFS USING QUEUE
    # -----------------------------
    def bfs(self, start_user):
        if start_user not in self.graph:
            print("User not found!")
            return

        visited = set()
        queue = deque([start_user])

        visited.add(start_user)

        print("\n=== BFS TRAVERSAL ===")

        while queue:
            current = queue.popleft()

            print(current)

            for friend in self.graph[current]:
                if friend not in visited:
                    visited.add(friend)
                    queue.append(friend)

    # -----------------------------
    # MERGE SORT
    # -----------------------------
    def merge_sort_users(self, users):
        if len(users) <= 1:
            return users

        mid = len(users) // 2

        left = self.merge_sort_users(users[:mid])
        right = self.merge_sort_users(users[mid:])

        return self.merge(left, right)

    def merge(self, left, right):
        result = []

        i = 0
        j = 0

        while i < len(left) and j < len(right):

            if left[i] < right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

        result.extend(left[i:])
        result.extend(right[j:])

        return result

    # -----------------------------
    # BINARY SEARCH
    # -----------------------------
    def binary_search_user(self, target):
        users = sorted(list(self.graph.keys()))

        left = 0
        right = len(users) - 1

        while left <= right:

            mid = (left + right) // 2

            if users[mid] == target:
                return True

            elif users[mid] < target:
                left = mid + 1

            else:
                right = mid - 1

        return False

    # -----------------------------
    # BENCHMARK
    # -----------------------------
    def benchmark_search(self):
        start = time.time()

        self.binary_search_user("Sarah")

        end = time.time()

        print(
            f"Binary Search Time: {(end - start) * 1000:.6f} ms"
        )