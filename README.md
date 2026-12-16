# Probing agency in conversational models

This research fork of [TalkTuner](https://arxiv.org/abs/2406.07882) studies three aspects of assistant behavior. Rigidity, independence and goal persistence each get a separate probe. The original dashboard and paper belong to the upstream authors.

## Follow the analysis

Trace one trait from [example generation](generate_behavioral_data.py) through [probe training](train_behavioral_traits.ipynb) to [intervention analysis](causality_test_on_behavioral_traits.ipynb). The [trait guide](BEHAVIORAL_TRAITS_README.md) describes the training workflow.

Start with the [run notes](output/README.md) and the [October 31 Llama 2 plot](output/20251031_111003/behavioral_traits_accuracy_plots_llama2.png). The notes identify a parsing change. Compare runs only after matching data generation, label encoding and training settings.

Run `python3 list_probe_runs.py` to inventory each output folder without loading a model. For example, the October 31 run ending in `111003` contains one accuracy chart and 123 confusion matrices.

## Offline check

```sh
python3 -m py_compile generate_behavioral_data.py train_behavioral_traits.py streamlit_probe_app.py
```

## Results and limits

The entry points parse. The plot is an archived probe result. Predicting an annotation from a hidden state alone does not establish causal control or general agency.

[TalkTuner project and authors at the original revision](https://github.com/thechenyuzhang/agency-chatbot-llm-dashboard/blob/5bdb5e16c1ad08a03c8688a6c0b55c417fac4409/README.md)
