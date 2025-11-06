# Part 3: Ethical Reflection - Bias in a Deployed AI Model

**Prompt:** *Your predictive model from Task 3 is deployed in a company. Discuss potential biases and how fairness tools like IBM AI Fairness 360 could address them.*

---

## Introduction: The 96.5% Accuracy Trap

Our Random Forest model achieved 96.5% accuracy in predicting "issue priority" (using the breast cancer dataset as a proxy). In a business context, this high accuracy figure is dangerous. It suggests the model is "correct" and "objective," which can lead to rapid, uncritical deployment.

However, this metric tells us *nothing* about the model's **fairness**. If our model is deployed to automate resource allocation (e.g., assigning engineers to bugs), it could easily learn and amplify existing human biases, leading to discriminatory and inefficient outcomes.

## 1. Potential Biases in the Dataset

The prompt mentions "underrepresented teams," which is a perfect example of real-world data bias. Even if our dataset isn't about breast cancer but about *historical issue tickets*, it would be full of human-generated biases.

Here are three major types of bias that would exist:

* **Historical Bias:** The dataset reflects the world *as it was*, not as it should be.
    * **Example:** Imagine a company where, historically, tasks from the "Payments" team (led by a senior VP) were always marked "High Priority," while tasks from the "Marketing" team (less technical) were often marked "Low Priority." The model will learn this pattern. It won't predict the *actual* technical severity; it will predict *who* reported the issue. An urgent security flaw from the Marketing team might be tagged "Low Priority," while a minor typo from Payments is tagged "High."

* **Representation Bias:** The dataset is not sampled evenly from all groups.
    * **Example:** If the company has 100 engineers in its US HQ and only 10 in a new Nairobi office, the model will be 90% trained on US-based issues. It may fail to understand or correctly prioritize issues specific to the Nairobi team (e.g., issues related to regional latency, different user behaviors, or localization), effectively "under-serving" that entire branch. The "underrepresented team" is literally under-represented in the data.

* **Measurement Bias:** The data we collect is a flawed proxy for what we *actually* want to measure.
    * **Example:** We use "number of days ticket was open" as a proxy for "task complexity." This seems logical. But what if one manager (e.g., a man) is encouraged to close tickets quickly to "boost his stats," while another manager (e.g., a woman) is praised for being "thorough," even if it takes longer? The model will incorrectly learn that the male manager's tasks are "simpler" and the female manager's tasks are "harder," creating a gender-biased feedback loop.

## 2. Addressing Biases with IBM AI Fairness 360

Relying on "accuracy" is insufficient. We must use a fairness toolkit, like **IBM AI Fairness 360 (AIF360)**, to audit and correct our model. AIF360 is an open-source library that provides metrics to *check for bias* and algorithms to *mitigate* it.

Here is how it would work:

### Step A: Identify (Detect Bias)

First, AIF360 asks us to define "privileged" and "unprivileged" groups and the "favorable outcome."
* **Protected Attribute:** `Team` (e.g., 'US-HQ' vs. 'Nairobi-Office')
* **Privileged Group:** `US-HQ`
* **Unprivileged Group:** `Nairobi-Office`
* **Favorable Outcome:** `High Priority` (getting your issue fixed fast)

We then use AIF360's metrics, like **Statistical Parity Difference**, to get a simple "Yes/No" answer to the question: "Is the Nairobi-Office team *less likely* to get a 'High Priority' outcome than the US-HQ team?" If the answer is yes, we have hard proof of bias.

### Step B: Mitigate (Fix Bias)

AIF360 provides algorithms to fix the bias at different stages of the ML pipeline:

1.  **Pre-processing (Fixing the Data):**
    * **Algorithm:** `Reweighing`
    * **How it works:** This algorithm would assign a higher "weight" to the data points from the "Nairobi-Office" (the unprivileged group). During training, the model is forced to pay more attention to correctly prioritizing their issues, balancing out the representation bias.

2.  **In-processing (Fixing the Model):**
    * **Algorithm:** `Adversarial Debiasing`
    * **How it works:** This is a brilliant approach. You train *two* models. The first is our "Predictor" (predicting priority). The second is an "Adversary" whose only job is to guess the *team* ('US-HQ' or 'Nairobi-Office') based on the Predictor's output. The Predictor is then trained to *fool* the Adversary. The goal is to create a model that predicts priority so well that the Adversary *cannot* tell which team submitted the issue. This effectively "blinds" the model to the protected attribute.

3.  **Post-processing (Fixing the Results):**
    * **Algorithm:** `Calibrated Equalized Odds`
    * **How it works:** This algorithm acts as a "judge" on the model's *output*. It looks at the model's predictions and systematically adjusts the probability threshold for the "Nairobi-Office" group to ensure their "High Priority" issues are classified correctly at the same rate as the "US-HQ" group, ensuring fairness in the final outcome.

## Conclusion

A 96.5% accurate model that is 100% unfair is a failed model. Deploying it would be irresponsible, causing real harm to underrepresented teams and exposing the company to risk. The true work of AI in software engineering is not just building a high-accuracy model, but proving it is also fair, robust, and ethical—a task that is impossible without tools like AI Fairness 360.
