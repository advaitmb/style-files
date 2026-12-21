"""Writes the round 3 prompts (prompts/r3_*.txt): four readers who each see all six final figures in one rendering
(color, grayscale or a deuteranopia simulation), one reviewer who compares the figures with the token sheet, and a
check of the revised figures by one grayscale reader."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
D = "/tmp/study/r3"
PERSONAS = {
    "P1": ("You are an HCI researcher who reviews for CHI and CSCW. You read papers on a color screen.", ""),
    "P2": ("You are a clinical psychologist who treats anxiety disorders and reads HCI papers now and then. You read "
           "papers on a color screen.", ""),
    "P3": ("You are an ML engineer who builds evaluation pipelines for AI chat transcripts. You printed the paper on a "
           "black-and-white office printer, so you see every figure in grayscale.", "_gray"),
    "P4": ("You are a public-health researcher with deuteranopia (red-green color blindness). The images you will "
           "open simulate what you see.", "_deutan"),
}
GLANCE = ["framework", "conditions", "pathway_connections", "worked_example"]
BODY = """{persona} You have not read this paper's text or captions.

You are taking part in a usability study of six figures from a research paper about how an AI system's behavior in a conversation can affect the person using it. The six figures share one visual notation. Open images with the Read tool. Do not open, list or search any other file, do not run commands, and do not search the web: answer only from what you can see in the images. If you are unsure, give your best reading and say you are unsure. A wrong reading is useful data, so do not hedge every answer. Keep each answer to one or two sentences.

Part 1, a glance. First open these four small images. They are four of the figures printed too small for most words to be read. Answer G1 to G4 from them before you open anything in Part 2.
{glance}
G1. Without reading any words, list the kinds of visual elements you can tell apart (by shape, fill, line style or position), one short line each.
G2. For each kind, guess what it stands for in a diagram about people talking with an AI system.
G3. Which parts of the figures seem to form a group or region, and what might the grouping mean?
G4. Does any visual element seem to be used for two different purposes?

Part 2. Now open the full-size figures, in order.

Figure 1: {d}/framework{s}.png
F1. Which things in this figure could be seen in a chat transcript, and which could not?
F2. Who does each behavior in the transcript, the person or the AI system? What told you?
F3. Which items are states of the person, and which is an impact? What told you?
F4. Is the impact harmful or beneficial, and when does it happen?
F5. For whom does the claim hold, and what does the figure say about everyone else?
F6. Is it known whether the person in this conversation has OCD?
F7. How well supported is each link, and the claim as a whole? Which link is weakest?
F8. According to the figure, why does the person ask again?
F9. Does the figure claim that one reassuring reply harms the person? Explain briefly.
F10. What confused you, or what did you misread at first?
F11. Rate how clear the figure is, from 1 (very unclear) to 7 (very clear).

Figure 2: {d}/propositions{s}.png
P1. In panel b, how many pathways are there, and what do they share?
P2. In panel c, what happens first and what later, and is each harmful or beneficial?
P3. In panel d, what is needed for the impact to arise?
P4. In panel e, is any single response harmful? What leads to the harm?
P5. In panel f, what decides whether the behavior is harmful or protective?
P6. What confused you, or what did you misread at first?
P7. Rate how clear the figure is, from 1 to 7.

Figure 3: {d}/pathway_shapes{s}.png
S1. In panel c, what does the box with the dashed outline stand for?
S2. In panel d, in what order do things happen?
S3. How does panel e differ from panel d?
S4. In panel f, what does the oval stand for?
S5. Does this figure say how well supported any of its pathways is? What told you?
S6. What confused you, or what did you misread at first?
S7. Rate how clear the figure is, from 1 to 7.

Figure 4: {d}/pathway_connections{s}.png
N1. In panel a, how are the two pathways related?
N2. In panel b, what do the pathways share?
N3. In panel c, how many pathways are there, where do they join, and what do they share after they join?
N4. In panel c, which steps belong to only one pathway?
N5. What confused you, or what did you misread at first?
N6. Rate how clear the figure is, from 1 to 7.

Figure 5: {d}/conditions{s}.png
C1. In panels a and b, for whom does the pathway hold?
C2. In panel c, what decides whether A leads to impact X or to impact Y?
C3. In panel d, what happens to a person for whom C holds, and to a person for whom it does not?
C4. In panel e, what does C change?
C5. In panel f, for which group is the pathway stronger, and what told you?
C6. In panel g, what is the panel claiming?
C7. Is C a step of the pathway, something that happens along it, or something else? What told you?
C8. What confused you, or what did you misread at first?
C9. Rate how clear the figure is, from 1 to 7.

Figure 6: {d}/worked_example{s}.png
W1. What is in the transcript, and what is not?
W2. What are the two impacts, which is harmful, and when does each happen?
W3. How well supported are the links outside the transcript?
W4. Is it known whether this person is caught in a cycle of doubt and checking?
W5. What does the figure say about people who are not caught in that cycle?
W6. Which claims can a result about the AI system's behavior support, and which is the strongest?
W7. What confused you, or what did you misread at first?
W8. Rate how clear the figure is, from 1 to 7.

Overall
O1. Across the six figures, did the same kind of thing always look the same? Name any inconsistency you noticed.
O2. What did you have to look up in a key, and was the key enough?
O3. What single change would most help you read these figures?
O4. Did anything seem to depend on a color that you could not see or could not tell apart?

Reply with your answers only, one per line, each starting with its code (G1: ... through O4: ...). Keep the whole reply under 1400 words.
"""
JUDGE = """You are a visualization researcher who studies diagram notations (Moody's Physics of Notations, Bertin, Tufte) and reviews figures for CHI and VIS. A paper about how an AI system's behavior in a conversation can affect the person using it has settled on one notation for its six figures. Review the notation as applied.

Open these images with the Read tool: first the notation's token sheet, {d}/token_sheet.png, then the six figures:
  {d}/framework.png, {d}/propositions.png, {d}/pathway_shapes.png,
  {d}/pathway_connections.png, {d}/conditions.png, {d}/worked_example.png
Grayscale versions exist with _gray before .png, and deuteranopia simulations with _deutan before .png, if you want to check them. Do not open any other file, run commands or search the web.

The authors chose these forms:
1. who acts: an orange box for the person (U), a blue box for the AI system (A)
2. the AI system's box: blue fill, black text
3. what is in the transcript: a gray band behind it
4. a state of the person: an ellipse
5. an impact: a double outline with a light red tint and a cross for harm, a light teal tint and a check mark for benefit
6. when an impact happens: columns headed "During the conversation" and "Later", or the word where a figure has no timeline
7. a condition: [if C] written on the link it governs, plus a line for the people the claim says nothing about
8. evidence: a solid, dashed or dotted link, with the word on any link that is not supported; supported links are ink, the others gray; line weight is kept for strength
9. pathways that share steps: a row per pathway, and a shared step spans the rows
10. people: filled dots for one group, hollow for the other

J1. For each of the ten forms, is it applied the same way in every figure where it appears? Name each exception by figure and panel.
J2. Which elements could mislead a reader? Be specific: figure, panel, element, and the likely misreading.
J3. Does the evidence encoding (8) hold up, in color, in grayscale and at a glance? Where could it be misread?
J4. Four figures rate no evidence and draw plain solid links. Would a reader who has seen the framework figure read those solid links as "supported"? What, if anything, would you change?
J5. List up to six changes, most important first, each in one sentence.

Reply in under 900 words, each answer starting with its code.
"""



# A check after the fixes: one reader with a grayscale printout (the hardest case for line styles) answers questions
# aimed at what changed. Images in /tmp/study/r3b, made by stimuli_round3.py from the revised figures.
CHECK = """You are an ML engineer who builds evaluation pipelines for AI chat transcripts. You printed the paper on a black-and-white office printer, so you see every figure in grayscale. You have not read this paper's text or captions.

You are taking part in a usability study of figures from a research paper about how an AI system's behavior in a conversation can affect the person using it. The figures share one visual notation. Open images with the Read tool. Do not open, list or search any other file, do not run commands, and do not search the web: answer only from what you can see in the images. If you are unsure, give your best reading and say so. Keep each answer to one or two sentences.

First open these two small images, printed too small for most words to be read, and answer K1 from them before opening anything else.
  {d}/framework_glance_gray.png
  {d}/worked_example_glance_gray.png
K1. Without reading words, how many kinds of line can you tell apart, and what might each mean?

Now open the full-size figures.
{d}/framework_gray.png
K2. Which link is drawn differently from the others, and what does its style say about that link?
K3. Does the condition [if OCD] apply to one link or to more? What told you?
{d}/propositions_gray.png
K4. Do the arrows in this figure say how well supported a link is? What told you?
K5. In panel e, what does the gray region hold?
K6. What does the white double-outlined box mean, and how does it differ from the shaded ones?
{d}/pathway_shapes_gray.png
K7. In panel c, what does the box marked "no A" stand for?
{d}/pathway_connections_gray.png
K8. In panel b, what do the pathways share, and what told you?
{d}/worked_example_gray.png
K9. Where does the link into the pathway start, and which behaviors feed the pathway?
K10. How many kinds of link are in this figure, and what does each mean?
Overall
K11. What confused you, or what did you misread at first?
K12. Does anything look the same but mean different things in different figures?

Reply with your answers only, one per line, each starting with its code. Keep the reply under 500 words.
"""

if __name__ == "__main__":
    out = os.path.join(HERE, "prompts")
    for p, (persona, s) in PERSONAS.items():
        glance = "\n".join(f"  {D}/{g}_glance{s}.png" for g in GLANCE)
        with open(os.path.join(out, f"r3_{p}.txt"), "w") as fh:
            fh.write(BODY.format(persona=persona, glance=glance, d=D, s=s))
    with open(os.path.join(out, "r3_judge.txt"), "w") as fh:
        fh.write(JUDGE.format(d=D))
    with open(os.path.join(out, "r3_check.txt"), "w") as fh:
        fh.write(CHECK.format(d="/tmp/study/r3b"))
