# ML research answers (Task 1) — PREPARED DRAFT

Rewrite each answer in your own words before submitting. Sources: Scikit-learn user guide, Google Machine Learning Crash Course, L5 SOD class notes. Sources were closed before writing.

**1. What is machine learning?**
Machine learning is a way of building programs that learn patterns from examples instead of having every rule written by hand. The program adjusts its internal settings using the data, then applies what it learned to new, unseen cases. In this project the examples are past students and the new case is a student whose result we want to predict.

**2. Supervised vs unsupervised learning.**
Supervised learning uses data that already includes the correct answer (the label): our CSV has `final_result`, so the model learns from labelled rows. Unsupervised learning gets data without labels and looks for structure by itself, for example grouping similar students into clusters. The project is supervised because every row carries the Pass/Fail answer.

**3. Classification vs regression.**
Classification predicts a category — for example Pass or Fail. Regression predicts a number — for example an exact mark like 73/100. Our project predicts a category, so it is classification. If it predicted the exact mark instead, it would become regression, and we would use a different model and different metrics (an error measure rather than accuracy and a confusion matrix).

**4. Why split into training and testing sets?**
The model must be judged on data it has never seen. If we tested on the same rows used for training, it could simply memorise them and look perfect while failing on new students — this is overfitting. Keeping 80% for training and 20% for testing with `random_state=42` gives an honest, repeatable estimate and exposes overfitting.

**5. Two ways ML can help a school.**
First, it can flag learners at risk early so teachers can support them before examinations. Second, it can help analyse which factors — such as attendance or study time — are linked to success, so the school can adjust teaching and timetables responsibly. A third use is recommending practice questions matched to a learner's weak areas. Predictions must support, not replace, teacher judgement.

**Sources:** Scikit-learn documentation (Decision Trees, metrics, train/test split); Google Machine Learning Crash Course; class notes.
