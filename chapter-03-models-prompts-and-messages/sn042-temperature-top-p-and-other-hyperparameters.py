# Chapter 3: Models, Prompts and Messages
# Section: Temperature, Top-P and Other Hyperparameters
# Language: python  |  source.md line 937
result = agent.run_sync(
    'Write a creative story.',
    model_settings=ModelSettings(temperature=0.9),
)
