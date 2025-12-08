###########################
# 6.0002 Problem Set 1a: Space Cows 
# Name:
# Collaborators:
# Time:

from ps1_partition import get_partitions
import time

#================================
# Part A: Transporting Space Cows
#================================
filename = 'ps1_cow_data.txt'

# Problem 1
def load_cows(filename):
    """
    Read the contents of the given file.  Assumes the file contents contain
    data in the form of comma-separated cow name, weight pairs, and return a
    dictionary containing cow names as keys and corresponding weights as values.

    Parameters:
    filename - the name of the data file as a string

    Returns:
    a dictionary of cow name (string), weight (int) pairs
    """
    #初始化
    cow_dict = {}#用于储存cow_data的字典
    file_handle = None#初始化文件句柄变量
    # 使用 'with' 语句，自动管理文件关闭，即使发生错误也是安全的
    filename = 'ps1_cow_data.txt'
    try:
        with open(filename, 'r') as f:
            # 直接遍历文件对象，不要用 while True
            for line in f:
                # 预处理：去空字符
                clean_line = line.strip()
                if not clean_line:
                    continue  # 跳过空行.跳过坏行，记录警告，然后继续读取下一行。
                # 解析数据
                try:
                    # 假设数据格式是 "Name,Weight"
                    # split 可能会受到额外的空格影响，但这通常是数据清洗的一部分
                    parts = clean_line.split(',')
                    if len(parts) != 2:
                        print(f"Skipping malformed line: {clean_line}")
                        continue

                    name = parts[0].strip()  # 再次strip以防万一 " Name "
                    weight = int(parts[1])

                    cow_dict[name] = weight#组成字典一个键值对

                except ValueError:
                    # 这是一个局部异常处理：只针对当前这一行
                    print(f"Skipping line with invalid weight: {clean_line}")

    except FileNotFoundError:
        # 这是一个全局异常处理：针对文件是否存在
        print(f"Error: File {filename} not found.")
        return {}  # 返回空字典而不是 None，防止后续代码崩溃
    return cow_dict

# Problem 2
def greedy_cow_transport(cows,limit=10):
    """
    Uses a greedy heuristic to determine an allocation of cows that attempts to
    minimize the number of spaceship trips needed to transport all the cows. The
    returned allocation of cows may or may not be optimal.
    The greedy heuristic should follow the following method:

    1. As long as the current trip can fit another cow, add the largest cow that will fit
        to the trip
    2. Once the trip is full, begin a new trip to transport the remaining cows

    Does not mutate the given dictionary of cows.

    Parameters:
    cows - a dictionary of name (string), weight (int) pairs
    limit - weight limit of the spaceship (an int)
    
    Returns:
    A list of lists, with each inner list containing the names of cows
    transported on a particular trip and the overall list containing all the
    trips
    """
    trips = []  # 最终结果 [[...], [...]]

    # 1. 创建排序后的副本 (List of tuples)
    # 提示：使用 sorted(), key参数, reverse=True
    # 初始化cows_left
    cows_left = sorted(cows.items(), key = lambda x: x[1], reverse=True)

    # 宏观循环：只要还有牛没运走，就得派新飞船
    while cows_left:

        current_trip = []
        total_weight = 0
        cows_rejected = []  # 这一趟没挤上去的倒霉蛋

        # 微观循环：遍历当前等待队列中的每一头牛
        for cow_data in cows_left:
            name, weight = cow_data

            # 核心判断逻辑：能装下吗？
            if total_weight + weight <= limit:
                # 能装下：装入 current_trip，更新 total_weight
                current_trip.append(cow_data)
                total_weight += weight
            else:
                # 装不下：把它扔进 rejected 列表，留给下一趟
                cows_rejected.append(cow_data)

        # 一趟微观循环结束了
        # 1. 记录这趟旅程
        trips.append([cow[0] for cow in current_trip])

        # 2. 状态更新：下一轮的等待队列，就是这一轮被 Rejected 的牛
        # 思考：如果没有这一步，while 循环会变成死循环吗？
        cows_left = cows_rejected

    return trips


# Problem 3
def brute_force_cow_transport(cows,limit = 10):
    """
    Finds the allocation of cows that minimizes the number of spaceship trips
    via brute force.  The brute force algorithm should follow the following method:

    1. Enumerate all possible ways that the cows can be divided into separate trips 
        Use the given get_partitions function in ps1_partition.py to help you!
    2. Select the allocation that minimizes the number of trips without making any trip
        that does not obey the weight limitation
            
    Does not mutate the given dictionary of cows.

    Parameters:
    cows - a dictionary of name (string), weight (int) pairs
    limit - weight limit of the spaceship (an int)
    
    Returns:
    A list of lists, with each inner list containing the names of cows
    transported on a particular trip and the overall list containing all the
    trips
    """
    #将字典 cows 转换为列表 (因为 get_partitions 需要列表)

    # 1. 数据转换：传递 (name, weight) 元组列表给生成器
    cows_list = list(cows.items())
    best_partition_with_data = None  # 存储包含数据的最优解
    min_trips = float('inf')

    for partition_with_data in get_partitions(cows_list):

        is_valid = True

        # 检查合法性 (Validity Check)
        for trip in partition_with_data:
            # t[1] 是重量 (Weight)
            trip_weight = sum([t[1] for t in trip])

            if trip_weight > limit:
                is_valid = False
                break

        # 如果通过了合法性检查:
        if is_valid:
            num_trips = len(partition_with_data)

            # 优化比较 (Optimization): 找到行程数最少的
            if num_trips < min_trips:
                min_trips = num_trips
                # 存储包含数据的最优解
                best_partition_with_data = partition_with_data

    # 5. 最终返回前：转换格式，只保留牛的名字
    if best_partition_with_data is None:
        return []  # 如果没有可行解，返回空列表

    final_result = []
    for trip in best_partition_with_data:
        # trip 仍然是 [('Name', Weight), ...]
        # 我们需要提取 t[0] (Name)
        names_only_trip = [t[0] for t in trip]
        final_result.append(names_only_trip)

    return final_result





        
# Problem 4
def compare_cow_transport_algorithms():
    """
    Using the data from ps1_cow_data.txt and the specified weight limit, run your
    greedy_cow_transport and brute_force_cow_transport functions here. Use the
    default weight limits of 10 for both greedy_cow_transport and
    brute_force_cow_transport.
    
    Print out the number of trips returned by each method, and how long each
    method takes to run in seconds.

    Returns:
    Does not return anything.
    """
    limit = 10

    #准备数据
    Cows_Dictionary = load_cows(filename)

    #1.Greedy贪心算法
    print("\n[Running Greedy Algorithm]...")
    Start_Time = time.time()
    Greedy_Result = greedy_cow_transport(Cows_Dictionary,limit)
    End_Time = time.time()
    Greedy_Time = End_Time - Start_Time

    print(f"Greedy Trips: {len(Greedy_Result)}")
    print(f"Greedy Time: {Greedy_Time:.6f} seconds")

    # 2. Brute Force 暴力算法
    print("\n[Running Brute Force Algorithm]...")
    Start_Time = time.time()
    Brute_Result = brute_force_cow_transport(Cows_Dictionary, limit)
    End_Time = time.time()
    Brute_Time = End_Time - Start_Time

    # [FIX] 修正了变量名引用
    print(f"Brute Force Trips: {len(Brute_Result)}")
    print(f"Brute Force Time: {Brute_Time:.6f} seconds")

# 记住在 main 块中调用它
if __name__ == '__main__':
    compare_cow_transport_algorithms()
