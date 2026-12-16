"""Figure 1 of the manuscript: the apixaban model, its scope in the whole body.

A: the whole-body PBPK model of apixaban (interactive): the organs of the
reference individual connected by the arterial and venous blood, with
apixaban and its metabolites O-demethyl apixaban (M2), its sulfate (M1) and
hydroxy apixaban (M7). A click on an organ shows what the model reads there;
the pointer over a process shows its equation. B: the schematic of the model:
the oral doses of apixaban (the tablet, which dissolves saturating with the
undissolved dose in the segments of the intestine, and the solution) and the
intravenous doses, the absorption along the segments of the intestine (the
lower ileum and the colon with the factors of the regional absorption), the
efflux of apixaban from the mucosa into the lumen (P-gp/BCRP), the metabolism
in the liver by CYP3A4 to M2 and M7 and the sulfation of M2 to M1, the
biliary excretion of the metabolites, the glomerular filtration of the
unbound apixaban, M1 and M7 into the urine, and the coagulation model, which
reads the total apixaban of the arm vein plasma: the anti-factor Xa activity,
the INR, the prothrombin time (PT), the modified prothrombin time (mPT) and
the activated partial thromboplastin time (aPTT). The model has a male and a
female build of the reference individuals, with the body weight, the
impairment of the renal function and of the liver (Child-Pugh) and the fed
state, and its fitted parameters carry their uncertainty from the adopted
fits.

Panel A of the preprint (Myshkina et al. 2026, Preprints.org 202605.0249 v1,
doi:10.20944/preprints202605.0249.v1), a drawing, is not reproduced: the
figure shows the interactive figures of the current model, which the factory
writes.
"""

#: the interactive snippets of the factory which the figure shows, in
#: `models/output/models` of the model: the anatomy, then the schematic
SNIPPETS: tuple[str, ...] = ("apixaban_body_body.html", "apixaban_body.html")
