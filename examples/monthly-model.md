# Worked monthly model

An illustrative repair service, using invented inputs to explain the calculation.
No rent, demand or pricing figure is a market observation. Every input is labelled
in [the source JSON](monthly-model.json); its provenance is this worked assumption.

| Assumption | Base |
|---|---:|
| Price per job | £20 |
| Jobs per month | 100 |
| Variable cost per job | £5 |
| Fixed monthly costs | £1,000 |
| Startup investment | £3,000 |

Revenue is £2,000; variable costs are £500; operating profit is £500/month.
Contribution is £15/job, giving `ceil(1000 / 15) = 67` jobs/month to break even.
Simple startup payback is `3000 / 500 = 6` months at constant profit.
At 60 jobs/month the operation loses £100 and has no payback; at 140 it earns
£1,100, giving about 2.73 months. These are scenarios, not probabilities.

The model excludes taxes, financing, working-capital changes, depreciation and
growth. Before a real recommendation, replace assumptions with dated quotes and
observed demand. Attach URLs or document names to those inputs; the tool checks
arithmetic, not whether a source is credible. No outside market facts are claimed.
