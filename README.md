<a href="https://arxiv.org/abs/2606.01640"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="brand/banner-dark.png">
  <img src="brand/banner-light.png" width="100%" alt="MobEvolve — An Agentic Self-Evolving Heuristic System for Interpretable Human Mobility Generation">
</picture></a>

<p align="center">
  <a href="#citation"><img src="https://img.shields.io/badge/AAAI-2027-254dc4?style=flat-square" alt="AAAI 2027"></a>
  <a href="https://arxiv.org/abs/2606.01640"><img src="https://img.shields.io/badge/arXiv-2606.01640-008574?style=flat-square" alt="Paper on arXiv"></a>
  <a href="https://yihongt.github.io/projects/mobevolve/"><img src="https://img.shields.io/badge/Project_Page-008574?style=flat-square" alt="Project Page"></a>
  <a href="#quickstart"><img src="https://img.shields.io/badge/Python-3.9%2B-254dc4?style=flat-square&logo=python&logoColor=white" alt="Python 3.9 and later"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-008574?style=flat-square" alt="MIT License"></a>
  <a href="docs/data.md"><img src="https://img.shields.io/badge/Data_guide-008574?style=flat-square" alt="Data guide"></a>
</p>

<p align="center">
  <strong>Junlin He<sup>*</sup> · Yihong Tang<sup>*</sup></strong> · Tong Nie · Ao Qu · Yuebing Liang · Hamzeh Alizadeh · Bang Liu · Wei Ma<sup>†</sup> · Lijun Sun<sup>†</sup><br>
  <sub>* Equal contribution &nbsp; &nbsp; † Corresponding authors</sub>
</p>

**MobEvolve generates daily trip chains from individual characteristics.** An LLM agent uses validation errors to refine the rules that govern travel decisions. The resulting generator runs locally without an LLM.

<p align="center"><img src="brand/commute.gif" width="100%" alt="A morning commute in miniature Montréal. Workers, students and retirees move between residential blocks, offices, parks and schools."></p>

*Montréal, 07:00–09:00. This illustration follows 240 synthetic residents. Travel patterns reflect [ARTM’s 2023 Montréal centre survey](https://www.artm.quebec/wp-content/uploads/2026/01/RP_montreal_centre_20260113.pdf).*

## Quickstart

Run the offline demo with Python 3.9 or later. No downloads or API keys are needed after cloning.

```bash
git clone https://github.com/YihongT/MobEvolve.git
cd MobEvolve
python3 demo.py
```

The demo prints a validation score and a 24-hour activity diary. This release covers the Singapore activity-only task. The Montréal location model and licensed surveys are outside its scope.

[Data format](docs/data.md) · [Code walkthrough](docs/experiments.md#from-the-paper-to-the-code) · [Run an experiment](docs/experiments.md) · [Evaluation metrics](docs/experiments.md#scoring)

## Citation

```bibtex
@article{he2026mobevolve,
  title={MobEvolve: An Agentic Self-Evolving Heuristic System for Interpretable Human Mobility Generation},
  author={He, Junlin and Tang, Yihong and Nie, Tong and Qu, Ao and Liang, Yuebing and Alizadeh, Hamzeh and Liu, Bang and Ma, Wei and Sun, Lijun},
  journal={arXiv preprint arXiv:2606.01640},
  year={2026}
}
```

## License

The code is available under the [MIT License](LICENSE). Survey data is excluded and requires separate permission from the providers.
