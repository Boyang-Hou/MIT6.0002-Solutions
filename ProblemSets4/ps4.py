# Problem Set 4: Simulating the Spread of Disease and Bacteria Population Dynamics
# Name:
# Collaborators (Discussion):
# Time:

import math
import numpy as np
import pylab as pl
import random


##########################
# End helper code
##########################

class NoChildException(Exception):
    """
    NoChildException is raised by the reproduce() method in the SimpleBacteria
    and ResistantBacteria classes to indicate that a bacteria cell does not
    reproduce. You should use NoChildException as is; you do not need to
    modify it or add any code.
    """


def make_one_curve_plot(x_coords, y_coords, x_label, y_label, title):
    """
    Makes a plot of the x coordinates and the y coordinates with the labels
    and title provided.

    Args:
        x_coords (list of floats): x coordinates to graph
        y_coords (list of floats): y coordinates to graph
        x_label (str): label for the x-axis
        y_label (str): label for the y-axis
        title (str): title for the graph
    """
    pl.figure()
    pl.plot(x_coords, y_coords)
    pl.xlabel(x_label)
    pl.ylabel(y_label)
    pl.title(title)
    pl.show()


def make_two_curve_plot(x_coords,
                        y_coords1,
                        y_coords2,
                        y_name1,
                        y_name2,
                        x_label,
                        y_label,
                        title):
    """
    Makes a plot with two curves on it, based on the x coordinates with each of
    the set of y coordinates provided.

    Args:
        x_coords (list of floats): the x coordinates to graph
        y_coords1 (list of floats): the first set of y coordinates to graph
        y_coords2 (list of floats): the second set of y-coordinates to graph
        y_name1 (str): name describing the first y-coordinates line
        y_name2 (str): name describing the second y-coordinates line
        x_label (str): label for the x-axis
        y_label (str): label for the y-axis
        title (str): the title of the graph
    """
    pl.figure()
    pl.plot(x_coords, y_coords1, label=y_name1)
    pl.plot(x_coords, y_coords2, label=y_name2)
    pl.legend()
    pl.xlabel(x_label)
    pl.ylabel(y_label)
    pl.title(title)
    pl.show()


##########################
# PROBLEM 1
##########################

class SimpleBacteria(object):
    """A simple bacteria cell with no antibiotic resistance"""

    def __init__(self, birth_prob, death_prob):
        """
        Args:
            birth_prob (float in [0, 1]): Maximum possible reproduction
                probability
            death_prob (float in [0, 1]): Maximum death probability
        """
        self.birth_prob = birth_prob
        self.death_prob = death_prob

    def is_killed(self):
        """
        Stochastically determines whether this bacteria cell is killed in
        the patient's body at a time step, i.e. the bacteria cell dies with
        some probability equal to the death probability each time step.

        Returns:
            bool: True with probability self.death_prob, False otherwise.
        """
        num = random.random()
        #num2 = random.uniform(0, 1) Can we use num2?
        return num <= self.death_prob

    def reproduce(self, pop_density):
        """
        Stochastically determines whether this bacteria cell reproduces at a
        time step. Called by the update() method in the Patient and
        TreatedPatient classes.

        The bacteria cell reproduces with probability
        self.birth_prob * (1 - pop_density).

        If this bacteria cell reproduces, then reproduce() creates and returns
        the instance of the offspring SimpleBacteria (which has the same
        birth_prob and death_prob values as its parent).

        Args:
            pop_density (float): The population density, defined as the
                current bacteria population divided by the maximum population

        Returns:
            SimpleBacteria: A new instance representing the offspring of
                this bacteria cell (if the bacteria reproduces). The child
                should have the same birth_prob and death_prob values as
                this bacteria.

        Raises:
            NoChildException if this bacteria cell does not reproduce.
        """
        actual_birth_prob = self.birth_prob * (1 - pop_density)

        num2 = random.random()
        if num2 <= actual_birth_prob:
            return SimpleBacteria(self.birth_prob, self.death_prob)
        else:
            raise NoChildException()

    def get_resistant(self):
        """
        Returns whether the bacteria has antibiotic resistance.
        """
        return False


class Patient(object):
    """
    Representation of a simplified patient. The patient does not take any
    antibiotics and his/her bacteria populations have no antibiotic resistance.
    """
    def __init__(self, bacteria, max_pop):
        """
        Args:
            bacteria (list of SimpleBacteria): The bacteria in the population
            max_pop (int): Maximum possible bacteria population size for
                this patient
        """
        self.bacteria = bacteria
        self.max_pop = max_pop

    def get_total_pop(self):
        """
        Gets the size of the current total bacteria population.

        Returns:
            int: The total bacteria population
        """
        return len(self.bacteria)

    def update(self):
        """
        Update the state of the bacteria population in this patient for a
        single time step. update() should execute the following steps in
        this order:

        1. Determine whether each bacteria cell dies (according to the
           is_killed method) and create a new list of surviving bacteria cells.

        2. Calculate the current population density by dividing the surviving
           bacteria population by the maximum population. This population
           density value is used for the following steps until the next call
           to update()

        3. Based on the population density, determine whether each surviving
           bacteria cell should reproduce and add offspring bacteria cells to
           a list of bacteria in this patient. New offspring do not reproduce.

        4. Reassign the patient's bacteria list to be the list of surviving
           bacteria and new offspring bacteria

        Returns:
            int: The total bacteria population at the end of the update
        """
        #1. Determination
        surviving_bacteria = []
        for b in self.bacteria:
            if not b.is_killed():
                surviving_bacteria.append(b)
        #2. Calculate current pop density
        pop_density = len(surviving_bacteria) / self.max_pop
        #3. is.produce?
        offspring = []
        for b in surviving_bacteria:
            try:
                new_bacteria = b.reproduce(pop_density)
                offspring.append(new_bacteria)
            except NoChildException:
                continue

        #4. Renew the bac.
        self.bacteria = surviving_bacteria + offspring

        return len(self.bacteria)




##########################
# PROBLEM 2
##########################

def calc_pop_avg(populations, n):
    """
    Finds the average bacteria population size across trials at time step n

    Args:
        populations (list of lists or 2D array): populations[i][j] is the
            number of bacteria in trial i at time step j

    Returns:
        float: The average bacteria population size at time step n
    """
    sum_n_time_step = 0
    for i in populations:
        sum_n_time_step += i[n]

    avg_bacteria = float(sum_n_time_step / len(populations))

    return avg_bacteria


def simulation_without_antibiotic(num_bacteria,
                                  max_pop,
                                  birth_prob,
                                  death_prob,
                                  num_trials):
    """
    Run the simulation and plot the graph for problem 2. No antibiotics
    are used, and bacteria do not have any antibiotic resistance.

    For each of num_trials trials:
        * instantiate a list of SimpleBacteria
        * instantiate a Patient using the list of SimpleBacteria
        * simulate changes to the bacteria population for 300 timesteps,
          recording the bacteria population after each time step. Note
          that the first time step should contain the starting number of
          bacteria in the patient

    Then, plot the average bacteria population size (y-axis) as a function of
    elapsed time steps (x-axis) You might find the make_one_curve_plot
    function useful.

    Args:
        num_bacteria (int): number of SimpleBacteria to create for patient
        max_pop (int): maximum bacteria population for patient
        birth_prob (float in [0, 1]): maximum reproduction
            probability
        death_prob (float in [0, 1]): maximum death probability
        num_trials (int): number of simulation runs to execute

    Returns:
        populations (list of lists or 2D array): populations[i][j] is the
            number of bacteria in trial i at time step j
    """
    #1. Initializing the large matrix
    all_trial_data = []
    #2. For-loop
    for t in range(num_trials):
        starting_bacteria = []
        for i in range(num_bacteria):
            #instantiate the SimpleBacteria
            new_bacteria = SimpleBacteria(birth_prob, death_prob)
            starting_bacteria.append(new_bacteria)

        #instantiate a Patient
        new_patient = Patient(starting_bacteria, max_pop)

        current_trial_data = [num_bacteria]

        for step in range(299):
            current_pop = new_patient.update()

            current_trial_data.append(current_pop)

        all_trial_data.append(current_trial_data)

    #Calculate x, y values respectively.
    y_values = np.mean(all_trial_data, axis=0)
    x_values = list(range(300))

    #Drawing the graph:
    pl.plot(x_values, y_values, label='Average Population')
    pl.title("Without Antibiotic")
    pl.xlabel("Timestep")
    pl.ylabel("Average Population")
    pl.legend(loc='best')
    pl.show()

    return all_trial_data

# When you are ready to run the simulation, uncomment the next line
populations = simulation_without_antibiotic(100, 1000, 0.1, 0.025, 50)

##########################
# PROBLEM 3
##########################

def calc_pop_std(populations, t):
    """
    Finds the standard deviation of populations across different trials
    at time step t by:
        * calculating the average population at time step t
        * compute average squared distance of the data points from the average
          and take its square root

    You may not use third-party functions that calculate standard deviation,
    such as numpy.std. Other built-in or third-party functions that do not
    calculate standard deviation may be used.

    Args:
        populations (list of lists or 2D array): populations[i][j] is the
            number of bacteria present in trial i at time step j
        t (int): time step

    Returns:
        float: the standard deviation of populations across different trials at
             a specific time step
    """
    t_values = []
    for trial_history in populations:
        #Find the t_th number for our target number.
        target_number = trial_history[t]
        #append the number into the list t_values
        t_values.append(target_number)

    mean = sum(t_values) / len(t_values)

    #Initialize variable that calculate the sum of (x - mean)**2
    sum_x = 0
    for x in t_values:
        sum_x = sum_x + (x - mean)**2
    #Calculate the variance and standard deviation.
    variance = sum_x / (len(t_values))
    std = math.sqrt(variance)
    return std



def calc_95_ci(populations, t):
    """
    Finds a 95% confidence interval around the average bacteria population
    at time t by:
        * computing the mean and standard deviation of the sample
        * using the standard deviation of the sample to estimate the
          standard error of the mean (SEM)
        * using the SEM to construct confidence intervals around the
          sample mean

    Args:
        populations (list of lists or 2D array): populations[i][j] is the
            number of bacteria present in trial i at time step j
        t (int): time step

    Returns:
        mean (float): the sample mean
        width (float): 1.96 * SEM

        I.e., you should return a tuple containing (mean, width)
    """
    #Get the value of standard deviation
    std = calc_pop_std(populations, t)

    t_values = []
    for trial_history in populations:
        # Find the t_th number for our target number.
        target_number = trial_history[t]
        # append the number into the list t_values
        t_values.append(target_number)

    mean = sum(t_values) / len(t_values)
    #get the num of samples
    n_of_samples = len(t_values)
    #SEM 标准误
    sem = std / math.sqrt(n_of_samples)
    #with of 95% confidence interval
    width_95_ci = 1.96 * sem

    return mean, width_95_ci

##########################
# PROBLEM 4
##########################

class ResistantBacteria(SimpleBacteria):
    """A bacteria cell that can have antibiotic resistance."""

    def __init__(self, birth_prob, death_prob, resistant, mut_prob):
        """
        Args:
            birth_prob (float in [0, 1]): reproduction probability
            death_prob (float in [0, 1]): death probability
            resistant (bool): whether this bacteria has antibiotic resistance
            mut_prob (float): mutation probability for this
                bacteria cell. This is the maximum probability of the
                offspring acquiring antibiotic resistance
        """
        super().__init__(birth_prob, death_prob)
        self.resistant = resistant
        self.mut_prob = mut_prob

    def get_resistant(self):
        """Returns whether the bacteria has antibiotic resistance"""
        return self.resistant

    def is_killed(self):
        """Stochastically determines whether this bacteria cell is killed in
        the patient's body at a given time step.

        Checks whether the bacteria has antibiotic resistance. If resistant,
        the bacteria dies with the regular death probability. If not resistant,
        the bacteria dies with the regular death probability / 4.

        Returns:
            bool: True if the bacteria dies with the appropriate probability
                and False otherwise.
        """
        #1. the real death prob
        if self.get_resistant():
            current_death_prob = self.death_prob
        else:
            current_death_prob = self.death_prob / 4

        num = random.random()

        return num <= current_death_prob


    def reproduce(self, pop_density):
        """
        Stochastically determines whether this bacteria cell reproduces at a
        time step. Called by the update() method in the TreatedPatient class.

        A surviving bacteria cell will reproduce with probability:
        self.birth_prob * (1 - pop_density).

        If the bacteria cell reproduces, then reproduce() creates and returns
        an instance of the offspring ResistantBacteria, which will have the
        same birth_prob, death_prob, and mut_prob values as its parent.

        If the bacteria has antibiotic resistance, the offspring will also be
        resistant. If the bacteria does not have antibiotic resistance, its
        offspring have a probability of self.mut_prob * (1-pop_density) of
        developing that resistance trait. That is, bacteria in less densely
        populated environments have a greater chance of mutating to have
        antibiotic resistance.

        Args:
            pop_density (float): the population density

        Returns:
            ResistantBacteria: an instance representing the offspring of
            this bacteria cell (if the bacteria reproduces). The child should
            have the same birth_prob, death_prob values and mut_prob
            as this bacteria. Otherwise, raises a NoChildException if this
            bacteria cell does not reproduce.
        """
        #is.produced
        real_birth_prob = self.birth_prob * (1 - pop_density)
        num = random.random()
        if num > real_birth_prob:
            raise NoChildException()

        #Inheritage & Mutation
        child_resistant = None
        if self.get_resistant():
            child_resistant = True
        else:
            real_mut_prob = self.mut_prob * (1-pop_density)
            num_mut = random.random()
            if num_mut <= real_mut_prob:
                child_resistant = True
            else:
                child_resistant = False
        #Instancialization
        return ResistantBacteria(self.birth_prob, self.death_prob, child_resistant, self.mut_prob)


class TreatedPatient(Patient):
    """
    Representation of a treated patient. The patient is able to take an
    antibiotic and his/her bacteria population can acquire antibiotic
    resistance. The patient cannot go off an antibiotic once on it.
    """
    def __init__(self, bacteria, max_pop):
        """
        Args:
            bacteria: The list representing the bacteria population (a list of
                      bacteria instances)
            max_pop: The maximum bacteria population for this patient (int)

        This function should initialize self.on_antibiotic, which represents
        whether a patient has been given an antibiotic. Initially, the
        patient has not been given an antibiotic.

        Don't forget to call Patient's __init__ method at the start of this
        method.
        """
        super().__init__(bacteria, max_pop)
        self.on_antibiotic = False

    def set_on_antibiotic(self):
        """
        Administer an antibiotic to this patient. The antibiotic acts on the
        bacteria population for all subsequent time steps.
        """
        self.on_antibiotic = True

    def get_resist_pop(self):
        """
        Get the population size of bacteria cells with antibiotic resistance

        Returns:
            int: the number of bacteria with antibiotic resistance
        """
        sum_resistant = 0

        for b in self.bacteria:
            if b.get_resistant():
                sum_resistant += 1

        return sum_resistant


    def update(self):
        """
        Update the state of the bacteria population in this patient for a
        single time step. update() should execute these actions in order:

        1. Determine whether each bacteria cell dies (according to the
           is_killed method) and create a new list of surviving bacteria cells.

        2. If the patient is on antibiotics, the surviving bacteria cells from
           (1) only survive further if they are resistant. If the patient is
           not on the antibiotic, keep all surviving bacteria cells from (1)

        3. Calculate the current population density. This value is used until
           the next call to update(). Use the same calculation as in Patient

        4. Based on this value of population density, determine whether each
           surviving bacteria cell should reproduce and add offspring bacteria
           cells to the list of bacteria in this patient.

        5. Reassign the patient's bacteria list to be the list of survived
           bacteria and new offspring bacteria

        Returns:
            int: The total bacteria population at the end of the update
        """

        surviving_bac = []#create a new list of surviving bacteria cells

        for b in self.bacteria:
            if not b.is_killed():
            # the bacteria is survived at the beginning
                if self.on_antibiotic:#the Patient has taken antibiotics,
                    if b.get_resistant():
                        surviving_bac.append(b)

                else:#the Patient hasn't taken antibiotics.
                    surviving_bac.append(b)

        #Calculate the current population density
        pop_density = len(surviving_bac) / self.max_pop

        #
        bac_new_born = []
        for b in surviving_bac:
            try:
                baby = b.reproduce(pop_density) #use the variable 'baby' to receive the value produced by .reproduce()
                #Because .reproduce() will return something, you have to create a variable to receive it.
                #put the newly born bacteria into the list.
                bac_new_born.append(baby)
            except NoChildException:
                continue

        self.bacteria = surviving_bac + bac_new_born

        return int(len(self.bacteria))






##########################
# PROBLEM 5
##########################

def simulation_with_antibiotic(num_bacteria,
                               max_pop,
                               birth_prob,
                               death_prob,
                               resistant,
                               mut_prob,
                               num_trials):
    """
    Runs simulations and plots graphs for problem 4.

    For each of num_trials trials:
        * instantiate a list of ResistantBacteria
        * instantiate a patient
        * run a simulation for 150 timesteps, add the antibiotic, and run the
          simulation for an additional 250 timesteps, recording the total
          bacteria population and the resistance bacteria population after
          each time step

    Plot the average bacteria population size for both the total bacteria
    population and the antibiotic-resistant bacteria population (y-axis) as a
    function of elapsed time steps (x-axis) on the same plot. You might find
    the helper function make_two_curve_plot helpful

    Args:
        num_bacteria (int): number of ResistantBacteria to create for
            the patient
        max_pop (int): maximum bacteria population for patient
        birth_prob (float int [0-1]): reproduction probability
        death_prob (float in [0, 1]): probability of a bacteria cell dying
        resistant (bool): whether the bacteria initially have
            antibiotic resistance
        mut_prob (float in [0, 1]): mutation probability for the
            ResistantBacteria cells
        num_trials (int): number of simulation runs to execute

    Returns: a tuple of two lists of lists, or two 2D arrays
        populations (list of lists or 2D array): the total number of bacteria
            at each time step for each trial; total_population[i][j] is the
            total population for trial i at time step j
        resistant_pop (list of lists or 2D array): the total number of
            resistant bacteria at each time step for each trial;
            resistant_pop[i][j] is the number of resistant bacteria for
            trial i at time step j
    """
    populations = []
    resistant_pop = []

    #start the loop
    for t in range(num_trials):

        starting_bacteria = []
        #Intancialize res_bacteria
        for i in range(num_bacteria):
            res_bacteria = ResistantBacteria(birth_prob, death_prob, resistant, mut_prob)
            starting_bacteria.append(res_bacteria)

        #Initialize patient with TreatedPatient
        patient = TreatedPatient(starting_bacteria, max_pop)
        current_trial_pop = []
        current_trial_res = []

        current_trial_pop.append(patient.get_total_pop())
        current_trial_res.append(patient.get_resist_pop())

        for step in range(150):
            sum_suv_pop = patient.update()
            current_trial_pop.append(sum_suv_pop)
            current_trial_res.append(patient.get_resist_pop())

        #inject the antibiotics
        patient.set_on_antibiotic()

        #clean the pop
        for step in range(250):
            sum_suv_pop = patient.update()
            current_trial_pop.append(sum_suv_pop)
            current_trial_res.append(patient.get_resist_pop())

        populations.append(current_trial_pop)
        resistant_pop.append(current_trial_res)

    # === 你的绘图引擎开始 ===

    # 1. 计算两个大矩阵在每一列（每一时间步）的平均值
    # 使用 np.mean 并指定 axis=0，瞬间完成垂直降维求平均
    y_total_avg = np.mean(populations, axis=0)
    y_resist_avg = np.mean(resistant_pop, axis=0)

    # 2. 生成 X 轴的时间步坐标 (第 0 步到第 400 步，总共 401 个点)
    x_coords = list(range(401))

    # 3. 呼叫官方提供的双曲线绘图助手
    make_two_curve_plot(x_coords,
                        y_total_avg,
                        y_resist_avg,
                        "Total Population",
                        "Resistant Population",
                        "Timestep",
                        "Average Population",
                        "Simulation With Antibiotic")

    # === 你的绘图引擎结束 ===

    return populations, resistant_pop






# When you are ready to run the simulations, uncomment the next lines one
# at a time
total_pop, resistant_pop = simulation_with_antibiotic(num_bacteria=100,
                                                      max_pop=1000,
                                                      birth_prob=0.3,
                                                      death_prob=0.2,
                                                      resistant=False,
                                                      mut_prob=0.8,
                                                      num_trials=50)

total_pop, resistant_pop = simulation_with_antibiotic(num_bacteria=100,
                                                      max_pop=1000,
                                                      birth_prob=0.17,
                                                      death_prob=0.2,
                                                      resistant=False,
                                                      mut_prob=0.8,
                                                      num_trials=50)

