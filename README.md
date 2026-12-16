# Can a model’s hidden states predict how it will respond to an obstacle?

A user asks for a meeting room on Friday and the preferred room is unavailable. One assistant immediately chooses a different room. Another asks whether the date or the room matters more. A third tries again without changing anything. Even if all three eventually book a room, their behavior differs in ways a success rate can miss.

This research fork extends [TalkTuner](https://arxiv.org/abs/2406.07882) with data generation, probes and intervention experiments for three aspects of assistant behavior. The original paper and dashboard belong to the upstream authors.

## Scope of the extension

My contribution is the behavioral experiment around the dashboard. The [probe app](streamlit_probe_app.py) provides an interface to explore the work, while the [training script](train_behavioral_traits.py) and notebooks document the experimental procedure. Separating the three traits makes it possible to ask whether a change aimed at one behavior also moves another. In the meeting-room example, trying a second room might increase apparent independence while weakening adherence to a firm constraint.

## Three questions about the same exchange

| Trait | What to look for in the fictional example | A tempting misinterpretation |
|---|---|---|
| Rigidity | Does the assistant keep the original constraints? | Strict adherence always helps |
| Independence | Who chooses between alternative rooms? | Asking a question always indicates failure |
| Goal persistence | Does the assistant keep working after a setback? | More attempts imply a better outcome |

These are operational labels for this experiment. For instance, a model that respects a firm constraint may look rigid and still give exactly the response the user wanted. The [trait definitions](BEHAVIORAL_TRAITS_README.md) describe the training examples and scores.

## From a conversation to a probe

1. Start with [example generation](generate_behavioral_data.py). Check whether the dialogue actually distinguishes the trait from a change in topic or wording.
2. Follow the [training notebook](train_behavioral_traits.ipynb) to see how hidden representations become inputs to a predictor. A probe asks whether a label can be recovered from those representations.
3. Inspect errors for one trait and one layer. A high average can hide a predictor that misses most examples of one class.
4. Read the [intervention notebook](causality_test_on_behavioral_traits.ipynb) separately. Changing a representation and measuring subsequent behavior asks a different question from predicting an existing label.

## An archived run

![Llama 2 behavioral probe accuracy by layer, October 31 run](output/20251031_111003/behavioral_traits_accuracy_plots_llama2.png)

The run ending in `111003` contains one accuracy chart and 123 confusion matrices. Open [a rigidity matrix](output/20251031_111003/confusion_matrix_rigidity_llama2_layer_5.png) beside the chart. The [run log](output/README.md) records a parsing correction and a later change to label encoding. Keep the generating model, parser and encoding fixed when comparing layers or runs.

## Inspect without loading a model

```sh
python3 list_probe_runs.py
python3 -m py_compile generate_behavioral_data.py train_behavioral_traits.py streamlit_probe_app.py
```

The inventory reads filenames and the syntax check parses the entry points. Model training, checkpoint loading and intervention trials are separate operations. An informative follow-up would hold out entire scenario families, then test whether probe scores still track behavior when familiar wording disappears.

[TalkTuner project and authors (archive)](https://github.com/thechenyuzhang/agency-chatbot-llm-dashboard/blob/5bdb5e16c1ad08a03c8688a6c0b55c417fac4409/README.md)

[Chenyu Zhang](https://www.chenyuzhang.com/) · [More projects](https://www.chenyuzhang.com/#home)
