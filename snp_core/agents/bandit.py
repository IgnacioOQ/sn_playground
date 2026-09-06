"""Tabular learners: decaying epsilon-greedy, UCB, and a contextual bandit.

Kept with their original research interface (integer actions,
``select_action()`` / ``update(action, reward)``; the contextual bandit uses
``choice(context)`` / ``update(context, arm, reward)``). The batch notebooks
drive these directly, so they do not implement the ``Agent`` protocol.
"""

import numpy as np

from snp_core.games.stag_hunt import ACTIONS


class DecayingEpsilonGreedyAgent:
    def __init__(self, epsilon_start=1.0, decay_rate=0.005, alpha=0.1):
        self.q_values = np.zeros(2)  # [Q(Stag), Q(Hare)]
        self.epsilon = epsilon_start
        self.decay_rate = decay_rate
        self.alpha = alpha  # Learning rate
        self.t = 0

    def select_action(self):
        self.t += 1
        # Decay epsilon
        current_epsilon = self.epsilon / (1 + self.decay_rate * self.t)

        if np.random.random() < current_epsilon:
            return np.random.choice(ACTIONS)
        else:
            # Break ties randomly to avoid defaulting to index 0 always
            max_q = np.max(self.q_values)
            best_actions = [a for a, q in enumerate(self.q_values) if q == max_q]
            return np.random.choice(best_actions)

    def update(self, action, reward):
        # Standard Q-learning update
        self.q_values[action] += self.alpha * (reward - self.q_values[action])


class UCBAgent:
    def __init__(self, c=2.0):
        self.q_values = np.zeros(2)  # Average reward
        self.counts = np.zeros(2)    # N_t(a)
        self.c = c                   # Exploration parameter
        self.t = 0

    def select_action(self):
        self.t += 1
        # Initialization: If an arm hasn't been pulled, pull it (standard UCB logic)
        for a in ACTIONS:
            if self.counts[a] == 0:
                return a

        # UCB Calculation
        ucb_values = self.q_values + self.c * np.sqrt(np.log(self.t) / self.counts)

        # Select max (break ties randomly)
        max_val = np.max(ucb_values)
        best_actions = [a for a, v in enumerate(ucb_values) if v == max_val]
        return np.random.choice(best_actions)

    def update(self, action, reward):
        self.counts[action] += 1
        n = self.counts[action]
        # Incremental average update
        self.q_values[action] += (1 / n) * (reward - self.q_values[action])


class ContextualBandit:
    def __init__(self, num_arms, num_contexts, explore_param, decay, min_explore, flag, choice_type='ucb', initial_q=0.0):
        self.num_arms = num_arms
        self.num_contexts = num_contexts

        # Initialize Q-values with the sweep parameter
        self.q_table = np.full((num_contexts, num_arms), initial_q)

        self.arm_counts = np.ones((num_contexts, num_arms))
        self.flag = flag
        self.choice_type = choice_type
        self.decay = decay
        self.min_explore = min_explore
        self.explore_param = explore_param
        self.time = 0
        self.UCB_estimation = np.zeros((num_contexts, num_arms))

    def choice(self, context):
        self.time += 1

        if self.choice_type == 'ucb':
            # UCB Calculation
            # Add small epsilon to denominator to avoid division by zero if counts are 0 (though we init at 1)
            confidence = self.explore_param * np.sqrt(np.log(self.time + 1) / (self.arm_counts[context]))
            self.UCB_estimation[context] = self.q_table[context] + confidence

            # Tie-breaking: critical when Q-values are identical (initialization)
            max_val = np.max(self.UCB_estimation[context])
            candidates = np.where(self.UCB_estimation[context] == max_val)[0]
            choice = np.random.choice(candidates)
        else:
            # Fallback (shouldn't be used in this sweep)
            choice = np.random.randint(self.num_arms)

        self.arm_counts[context, choice] += 1
        return choice

    def update(self, context, arm, reward):
        # Standard Q-learning / Average update
        # Q_new = Q_old + (1/N) * (Reward - Q_old)
        alpha = 1.0 / self.arm_counts[context, arm]
        self.q_table[context, arm] += alpha * (reward - self.q_table[context, arm])

        # Decay the exploration parameter (UCB 'c' value)
        self.explore_param = max(self.min_explore, self.explore_param * self.decay)
