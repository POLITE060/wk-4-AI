Part 1:

Q1

 #How AI-Driven Code Generation Tools Reduce Development Time
 
1. Auto-completion & Code Suggestions

They provide real-time code snippets, autocomplete functions, and boilerplate code as you type.

Saves time on writing repetitive code patterns and syntax.

2. Accelerate Prototyping

You can quickly generate working code for standard tasks (e.g., data processing, API calls, UI components).

Helps move faster from idea to prototype without building everything from scratch.

3. Reduce Context Switching

Instead of searching online for code examples or documentation, developers get suggestions inline.

Keeps focus within the code editor, improving flow and concentration.

4. Aid Learning & Exploration

Newcomers or developers unfamiliar with a language/framework get guided code snippets.

Encourages trying new libraries or APIs with less friction.

5. Help with Boilerplate & Edge Cases

Generates boilerplate that’s usually tedious to write (e.g., tests, configurations).

Sometimes suggests code to handle error cases or input validation automatically.

 #Limitations of AI Code Generation Tools
 
1. Context Understanding is Limited

They don’t truly understand the full project context or requirements.

Suggestions may be syntactically correct but semantically wrong or unsafe.

2. Can Introduce Bugs or Vulnerabilities

Auto-generated code may include security flaws, inefficient algorithms, or deprecated APIs.

Blindly accepting suggestions without review can cause hidden issues.

3. Bias Toward Training Data

Models are trained on public code repositories, so suggestions reflect common patterns—good or bad.

May perpetuate outdated practices or licensing issues.

4. Lack of Domain-Specific Knowledge

Tools struggle with highly specialized, proprietary, or niche domains.

May generate generic code that needs significant customization.

5. Potential for Over-Reliance

Developers might become too dependent, reducing their problem-solving and coding skills.

Risk of less critical thinking about design and architecture.

6. Incomplete or Incorrect Code

Suggestions are sometimes partial snippets that require additional editing.

May not handle complex logic or multi-file integrations well.


Q2

Learning Type	Description

Supervised Learning	Learns from labeled data (e.g., "bug" or "no bug")
Unsupervised Learning	Learns patterns from unlabeled data (no predefined bug labels)


Q3

 Why Bias Mitigation Matters in AI-Powered Personalization
 
1. Fairness & Inclusivity

<>AI models can unintentionally favor certain user groups over others (e.g., based on gender, ethnicity, age).

<>Without bias mitigation, some users may get less relevant or even exclusionary experiences.

<>Ensuring fairness means everyone gets equitable access to personalized content or features.

2. Trust & User Satisfaction

<>Biased personalization leads to frustration, loss of trust, and perception of discrimination.

<>Users expect platforms to respect their preferences without unfair treatment.

<>Reducing bias fosters positive relationships and long-term engagement.

3. Legal & Ethical Compliance

<>Many regions have laws against discrimination (e.g., GDPR, EEOC).

<>AI that discriminates, even unintentionally, can cause legal risks and damage to brand reputation.

<>Bias mitigation helps companies comply with regulations and ethical standards.

4. Business Impact

<>Biased recommendations may alienate valuable customer segments.

<>Diverse and fair personalization can increase reach, retention, and conversion rates.

<>Helps avoid negative PR and costly fixes later.

5. Accuracy & Quality of Personalization

<>Bias can skew AI predictions, causing inaccurate or irrelevant content delivery.

<>Mitigating bias improves the overall quality and relevance of personalization.

<>Leads to better user experience and outcomes.


2.How AIOps Improves Software Deployment Efficiency

1. Predictive Issue Detection & Automated Remediation

<>What: AIOps platforms analyze logs, metrics, and events across the deployment pipeline in real time.

<>How it helps: They predict potential failures or bottlenecks before deployment or during rollout.

<>Result: Automatically trigger remediation workflows or alerts to fix issues without human intervention, reducing downtime and accelerating deployment cycles.

Example:
AIOps detects abnormal latency spikes during deployment tests, automatically rolling back the deployment and notifying the team, avoiding a faulty release.

2. Intelligent Automation of Deployment Tasks

<>What: AIOps leverages machine learning to optimize and automate repetitive, error-prone deployment steps.

<>How it helps: It can intelligently sequence tasks like environment provisioning, configuration, testing, and monitoring setup based on historical success patterns.

<>Result: Reduces manual errors, accelerates pipeline execution, and ensures consistent, reliable deployments.


part 2:

Task 1:


1.def sort_dicts_by_key(dict_list, sort_key, reverse=False):
    """
    Sorts a list of dictionaries by the specified key.

    Parameters:
    - dict_list: List[dict] - list of dictionaries to sort
    - sort_key: str - the key in dictionaries to sort by
    - reverse: bool - sort descending if True, ascending if False (default)

    Returns:
    - List[dict] - sorted list of dictionaries
    """
    return sorted(dict_list, key=lambda x: x.get(sort_key, None), reverse=reverse)


2. #AI-Suggested Code

def sort_dicts_by_key(dict_list, sort_key, reverse=False):
    return sorted(dict_list, key=lambda x: x.get(sort_key, None), reverse=reverse)

 #Manual Implementation (Basic Approach)

def sort_dicts_by_key_manual(dict_list, sort_key):
    # Bubble sort (inefficient but illustrative)
    n = len(dict_list)
    for i in range(n):
        for j in range(0, n-i-1):
            if dict_list[j][sort_key] > dict_list[j+1][sort_key]:
                dict_list[j], dict_list[j+1] = dict_list[j+1], dict_list[j]
    return dict_list


3.  AI-Suggested Version

def sort_dicts_by_key(dict_list, sort_key, reverse=False):
    return sorted(dict_list, key=lambda x: x.get(sort_key, None), reverse=reverse)

 #Efficiency:

<>Uses Python’s built-in sorted() function, which is implemented using Timsort.

<>Time complexity: O(n log n)

<>Highly optimized in C under the hood — performs well even on large lists.



Task 2:

1. valid credentials

2. success rates

3.  #How AI Improves Test Coverage

1. Automatically Generates Test Cases

<>What it does: AI analyzes code, user flows, or past test data to create new test cases.

<>Benefit: Covers edge cases and scenarios that human testers might miss.

<>Tools: Diffblue Cover, EvoSuite, Testim, Microsoft Inteligency


2. Intelligent Test Prioritization

<>What it does: AI ranks which tests are most critical based on risk, usage frequency, or code changes.

<>Benefit: Ensures that high-impact paths are always tested first, even if full testing isn’t possible.

<>Tools: Launchable, Test.ai, AI Test Optimizer

3. Detects Gaps in Coverage

<>What it does: AI reviews code or test logs to identify untested logic, conditions, or branches.

<>Benefit: Alerts developers where manual testing missed functionality.

<>Tools: Code coverage analyzers with ML (e.g., DeepCode, SonarQube with AI)

4. Automates Exploratory Testing

<>What it does: AI simulates human-like interactions to explore and test applications dynamically.

<>Benefit: Finds unexpected bugs or UI logic errors without pre-written test cases.

<>Tools: Testim, Applitools Eyes, Functionize

5. Learns from Past Defects

<>What it does: AI models analyze past bug reports and test failures to predict likely weak spots.

<>Benefit: Focuses future tests on historically problematic areas, improving targeted coverage.



Task 3:

1.label

2. low

3.  Step-by-Step: Evaluation with Accuracy & F1 Score

 1. Import Libraries and Load Data
 
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, f1_score

# Load Iris dataset
iris = load_iris()
X, y = iris.data, iris.target

# Split into train and test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)


3. Predict and Evaluate

# Make predictions
y_pred = model.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)

# Calculate F1 score (for multi-class)
f1 = f1_score(y_test, y_pred, average='macro')  # or 'weighted'

# Print results
print("Accuracy:", accuracy)
print("F1 Score:", f1)


