# Does a probe detect assistant behavior or just repeat one label?

In a saved Llama 2 run, a probe trying to read **rigidity** from layer 5 returned the same prediction for all **60 examples**. It got 20 right. That one-third accuracy hides a much more useful finding. The probe never distinguished any of the three classes.

I extended the [TalkTuner research dashboard](https://yc015.github.io/TalkTuner-a-dashboard-ui-for-chatbot-llm/) with an experiment on assistant behavior. My work covers generating examples, training predictors on hidden representations and exploring interventions. The original dashboard and [TalkTuner paper](https://arxiv.org/abs/2406.07882) are the work of the upstream authors.

## Read the failure before the accuracy curve

![At layer 5, every rigidity prediction falls in class 1, with 20 examples from each true class](output/20251031_111003/confusion_matrix_rigidity_llama2_layer_5.png)

The rows are reference labels 0, 0.5 and 1. The columns are predictions. All three rows end in the rightmost column. Even a classifier with no access to the conversation could match this result by always returning 1.

## Three questions about one setback

A user asks for a meeting room on Friday and the preferred room is unavailable. One assistant picks a replacement, one asks which constraint matters most and one repeatedly tries the same room. All three might eventually make a booking.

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

The [interactive probe app](streamlit_probe_app.py) and [training code](train_behavioral_traits.py) connect the classifier to the representation being measured. A convincing steering test would hold the request fixed, compare responses with and without intervention and have independent raters score all three traits. A change in the predicted score alone leaves the behavioral question open.

<details>
<summary>Inspect the other layers and check the experiment files</summary>

![Llama 2 behavioral probe accuracy by layer, October 31 run](output/20251031_111003/behavioral_traits_accuracy_plots_llama2.png)

The run ending in `111003` contains one accuracy chart and 123 confusion matrices. Open [a rigidity matrix](output/20251031_111003/confusion_matrix_rigidity_llama2_layer_5.png) beside the chart. The [run log](output/README.md) records a parsing correction and a later change to label encoding. Keep the generating model, parser and encoding fixed when comparing layers or runs.

```sh
python3 list_probe_runs.py
python3 -m py_compile generate_behavioral_data.py train_behavioral_traits.py streamlit_probe_app.py
```

The inventory reads filenames and the syntax check parses the entry points. Model training, checkpoint loading and intervention trials are separate operations. An informative follow-up would hold out entire scenario families, then test whether probe scores still track behavior when familiar wording disappears.

</details>

[TalkTuner project and authors (archive)](https://github.com/thechenyuzhang/agency-chatbot-llm-dashboard/blob/5bdb5e16c1ad08a03c8688a6c0b55c417fac4409/README.md)

[Chenyu Zhang](https://www.chenyuzhang.com/) · [More projects](https://www.chenyuzhang.com/#home)
