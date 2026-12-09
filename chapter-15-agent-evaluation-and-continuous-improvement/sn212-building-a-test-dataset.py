# Chapter 15: Agent Evaluation and Continuous Improvement
# Section: Building a Test Dataset
# Language: python  |  source.md line 5719
from pydantic_evals import Dataset, Case

# Create a dataset for your support agent
support_dataset = Dataset(
    name='customer-support-evaluation',
    cases=[
        Case(
            name='password-reset',
            inputs='How do I reset my password?',
            expected_output=(
                'You can reset your password by clicking "Forgot Password" '
                'on the login page and following the email instructions.'
            ),
            metadata={'category': 'account'},
        ),
        Case(
            name='return-policy',
            inputs='What is your return policy?',
            expected_output=(
                'We accept returns within 30 days of purchase for unused items. '
                'Original receipt required.'
            ),
            metadata={'category': 'policies'},
        ),
        Case(
            name='shipping-times',
            inputs='How long does shipping take?',
            expected_output=(
                'Standard shipping takes 5-7 business days. '
                'Express shipping is available for 2-3 business days.'
            ),
            metadata={'category': 'shipping'},
        ),
        Case(
            name='billing-issue',
            inputs='I was charged twice for order #12345',
            expected_output=(
                'I apologize for the duplicate charge. I can help resolve this. '
                'Could you confirm the email address associated with your account?'
            ),
            metadata={'category': 'billing'},
        ),
        Case(
            name='feature-request',
            inputs='Do you plan to add dark mode?',
            expected_output=(
                'Dark mode is on our roadmap. I cannot share a specific release date, '
                'but I can add your feedback to our feature request list.'
            ),
            metadata={'category': 'features'},
        ),
    ],
)
