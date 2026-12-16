---
title: "FZ Theory: Primary Life, Internal Time, and Nested Realities"
author: "DarwinUroborovich"
date: "9 December 2026"
lang: en-US
version: "2.4"
---

**Conceptual preprint. Version 2.4**

## Abstract

FZ is proposed as a conception of the origin of primary life and its foundation, extending beyond the history of Earth or the observable Universe. Primacy is defined through the realization relation: the subject of inquiry is a foundation that is not itself an internal system of another carrier in the chain under consideration. The central hypothesis is the joint realization of a generative foundation and a self-sustaining observing organization. Their unity is termed a minimal self-consistent pair, MSCP. Time is defined through relations between changes and the readings of internal clocks; memory enables the recording of a history. Possible nested realities have their own dynamics and methods of keeping time.

The formal treatment separates ontological postulates from results provable within specified mathematical structures. An exact criterion for at least one success is formulated in terms of conditional probabilities following preceding failures. Counterexamples are given to the inference that any event is inevitable merely because the number of possibilities is infinite. In a finite partially observable task, the advantage of one retained bit over the entire specified reactive class is proved. Conditions for recovery and survival under noise are established. Measures on laws, on pairs consisting of a law and an initial state, and on observed histories are distinguished. A realization of a daughter automaton with variable carrier delays is constructed. It is shown that a common positive multiplier of the full dynamics, also acting on internal clocks, can be removed by reparameterization over the corresponding range.

The mathematical results characterize conditional mechanisms of reachability, memory, and internal time. Applying them to the origin of primary life requires justification of the class of realizable configurations, the measure or reachability rule, and the connection between formal success and physical realization. The article formulates these bridging assumptions and a program for assessing them. Subjective consciousness is identified as an additional hypothesis, distinct from the registration of information.

**Keywords:** FZ; primary life; PND; MSCP; self-consistency; internal time; functional memory; conditional probability; nested realities.

## 1. Subject and Formulation

Explaining the origin of a particular world does not necessarily explain the origin of the very possibility of life. Even if the observable Universe arose through some physical process or is realized on an external carrier, the question remains of the foundation that makes life, observation, and the subsequent generation of organized environments possible. FZ addresses this question.

Primary life means life that is primary relative to a chain of realizations. In the absence of shared external clocks, “first” does not mean “earlier than everything else on a single calendar.” It identifies a position in a structure of dependence. Our world may occupy any level of the proposed hierarchy; the theory assigns it no level number and does not assume that human life is primary.

The central thesis of FZ is that the primary successful manifestation may jointly include a stable foundation, distinguishable states, internal relations of change, and an organization that uses information for its own preservation. Temporal history is described within this structure. Further realities, if permitted by its laws and resources, may be realized as daughter systems.

The article comprises three related levels. The first establishes concepts and ontological postulates. The second establishes conditional mathematical results concerning reachability, memory, recovery, and time. The third specifies requirements for the physical application of these results. This separation allows individual propositions to be assessed without accepting the entire conception in advance.

The probability identities and reparameterization results presented here draw on standard mathematical methods. Their role in FZ is to clarify the conditions of the initial hypothesis. The finite constructions provide explicit examples and counterexamples; they are not identified with living organisms. Detailed proofs for these constructions are given in Appendices A–E, and executable checks accompany the article.

## 2. Concepts and Postulates

### 2.1. Absolute Nothing and the Prephysical Formulation

In strict philosophical usage, absolute Nothing means the absence of objects, relations, properties, time, laws, and a specified space of possibilities. A random process cannot be obtained directly from this definition: fluctuations, probabilities, and sequences require a structure that the definition does not provide.

For a working description, **PND** (*pre-existential null domain*) is introduced. This term denotes the absence of a prespecified physical world: space, metric time, matter, and established physical dynamics. PND is neither a quantum vacuum nor empty space. Nor is it an empty sample space: an ordinary probability measure cannot simultaneously satisfy $\mu(\varnothing)=0$ and $\mu(\mathcal C)=1$ when $\mathcal C=\varnothing$.

The space of admissible descriptions $\mathcal C$ is therefore introduced as a separate assumption of the formal analysis. The existence of a description does not prove the physical existence of the object described. The absence of a known prohibition on manifestation motivates the hypothesis but does not replace a justification of the possibility or mechanism of realization.

Four relations must be distinguished. Conceivability means that a description can be formulated. Logical admissibility means consistency with the chosen rules. Dynamical admissibility means compatibility with the specified transitions. Realization means the actual existence attributed to a configuration. Moving between these relations requires additional propositions.

### 2.2. Foundation, Registration, and Primary Life

The **generative foundation $G_0$** is a proposed structure admitting distinguishable states, relations among them, and the preservation of organization. It is not, by definition, placed in a pre-existing space. If spatial relations arise, they are properties of the realized structure itself.

The term “activity of the foundation” does not introduce physical energy without a definition. To speak of energy as a measurable quantity, its dimensions, dynamics, and relation to other observables must be specified. Conservation laws apply within mathematical structures under the relevant conditions and symmetries; they do not establish the existence of a physical energy carrier outside those conditions.[^noether]

A **registering subsystem $O$** responds to differences in its accessible environment and retains a distinguishable trace of at least some of those differences. Registration requires dependence of the state on the input and some retention of the trace. A fixed point or an unchanging object does not, by itself, satisfy this functional requirement.

**Primary life $L_0$** is a working concept of an organization that maintains itself over an interval of its internal dynamics, acquires and retains information, and uses that information in responsive changes. This is a functional definition of the class under investigation, independent of terrestrial biochemistry. It requires the system boundaries, viability set, admissible disturbances, and resources to be specified.

For finite constructions, the weaker notion of a **functional candidate $L_f$** is used: a system with explicitly specified states, memory, a viability set, and a testable information loop. A statement about $L_f$ does not automatically carry over to primary life $L_0$.

**Subjective consciousness** means the presence of first-person experience. Memory, registration, and feedback do not constitute a sufficient mathematical criterion for such experience. A hypothesis of primary consciousness may supplement FZ, but its content must be specified separately.

### 2.3. The Minimal Self-Consistent Pair

Denote the proposed unity of the primary foundation and the organization of life by

$$
\mathrm{MSCP}_0=(G_0,L_0),\qquad O_0\subseteq L_0.
$$

The abbreviation **MSCP** stands for *minimal self-consistent pair*. The inclusion $O_0\subseteq L_0$ denotes a functional component, not necessarily a location in a separate spatial region.

The foundation provides the conditions for the activity of life; the observing organization provides an internal record of history. The central postulate concerns their joint realization. It is stronger than the joint admissibility of descriptions. At the same time, the joint realization of a complete history does not imply the presence of a fully formed observer at its earliest temporal slice. The latter is an additional, stronger hypothesis.

The minimality of MSCP is understood as the sufficiency of its organization for the stated functions. Without a chosen ordering by complexity, resources, or size, one cannot assert the existence of a unique least pair. The specific minimum amount of memory proved below for a control task concerns a defined class of controllers and does not resolve the minimality problem for MSCP.

### 2.4. System of Postulates

**A1. Prephysical formulation.** No ready-made physical world, external metric timer, or pre-existing creator is assumed. A space of admissible descriptions $\mathcal C$ is introduced for analysis; logic and mathematics serve as descriptive tools.

**A2. Possibility of a successful configuration.** A nonempty class $\mathcal S\subseteq\mathcal C$ is assumed to be compatible with a stable foundation and primary life. In the probabilistic version, measurability of $\mathcal S$ and the stronger assumption $\mu(\mathcal S)>0$, or another precisely specified reachability condition, are required.

**A3. Unbounded availability.** An unbounded family of possibilities for realization is admitted. Almost-sure success additionally requires a joint distribution satisfying the criterion of Section 3. Unboundedness is not a duration of waiting in Nothing.

**A4. Self-consistency and stability.** A successful configuration admits a consistent description and preserves the necessary organization in its internal dynamics. Logical consistency and dynamical stability are distinct requirements.

**A5. Joint primary realization.** The primary foundation of the well-founded chain under consideration and primary observing life form an MSCP. The organization of life is a component of this manifestation. This postulate is not derived from a probability formula.

**A6. Internal time.** Temporal description arises through relations between changes in the realized structure and its internal clocks. The metric of time, causal order, thermodynamic arrow, and experienced history each require their own conditions.

**A7. Well-foundedness of the chain.** The baseline scenario contains a foundation that is not realized within another carrier in this chain. The possibility of an infinite regress with no minimal element is not logically excluded; it corresponds to a different formulation.

**A8. Subsequent realizations.** A realized foundation may support daughter organized environments if its laws and resources permit. Increasing definiteness of rules and forms of organization, termed condensation, is a possible scenario rather than a necessary law governing all levels.

The postulates establish a research framework. Proving the consistency of the entire ontology would require a model satisfying all its formalized requirements. The proofs below concern specific mathematical formulations.

### 2.5. Difference, Stability, and History

A first difference means that states can be distinguished. It does not yet imply a transition law, the ability to retain a trace, the maintenance of organization, or subjective experience. These properties belong to a stronger definition of the successful class.

A logically inconsistent description should not be treated as a world that came into existence and then disintegrated because of a contradiction. It may have no realization. By contrast, the disintegration of a consistent dynamical system is an event within already specified rules. Without a specific mechanism, “return to Nothing” remains a metaphor for the absence of a persisting result.

Stability permits continuous changes in states and components. What persists may be an organization of relations rather than particular material constituents. The primary structure of life is therefore considered a process maintaining a certain class of states.

A complete configuration can be described as an admissible internal history. Its formal sampling does not require an external observer running through frames according to an external clock. Nevertheless, a mathematical description of a set of histories does not, by itself, explain the physical realization of even one of them.

## 3. The Probabilistic Core

### 3.1. Formulation

Let $(\Omega,\mathcal F,\mathbb P)$ be a probability space with a countably additive measure, and let $A_n$ be the event of success at possibility number $n$. If configurations are sampled from $(\mathcal C,\Sigma_{\mathcal C},\mu)$, success means membership in the measurable class $\mathcal S$.

The index $n$ enumerates elements of a formal procedure. It does not denote physical time before the world came into existence. Positivity of $\mu(\mathcal S)$, the sampling law, and the connection between the procedure and realization are separate assumptions.

The results in this section use standard properties of probability measures: the chain rule, continuity of measure, and moment bounds. Their application makes it possible to express precisely the conditions under which the successful class is accessible.[^durrett]

### 3.2. T1. Independent Identically Distributed Trials

**Assumptions.** The events $A_1,A_2,\ldots$ are jointly independent and $\mathbb P(A_n)=p$, where $0<p<1$.

**Statement.** The probability of at least one success in $N$ trials is

$$
P_N=\mathbb P\!\left(\bigcup_{n=1}^{N}A_n\right)=1-(1-p)^N,
$$

and in an infinite sequence,

$$
\mathbb P\!\left(\bigcup_{n=1}^{\infty}A_n\right)=1.
$$

**Proof.** The complementary event consists of failures in all of the first $N$ trials. Independence gives its probability as $(1-p)^N$. Since $0<1-p<1$, this quantity tends to zero. Continuity of measure along the increasing sequence of finite unions gives the second equality.

For every finite $N$, the probability is less than one. In the limit, success occurs almost surely: exceptional outcomes of measure zero remain possible. When $p=0$, a countable family of trials does not create a positive probability of success; when $p=1$, the first trial ensures success.

### 3.3. T2. A Criterion in Terms of Conditional Probabilities

Set

$$
B_0=\Omega,\qquad
B_n=\bigcap_{k=1}^{n}A_k^c,\qquad
q_n=\mathbb P(A_n\mid B_{n-1}).
$$

The conditional probability $q_n$ is defined as long as $\mathbb P(B_{n-1})>0$.

**Statement.** As long as all the conditional probabilities involved are defined,

$$
\mathbb P(B_N)=\prod_{n=1}^{N}(1-q_n).
$$

If, at some step, a defined $q_n=1$, then $\mathbb P(B_N)=0$ for all subsequent $N$. If all $q_n<1$, then

$$
\mathbb P\!\left(\bigcup_{n=1}^{\infty}A_n\right)=1
\quad\Longleftrightarrow\quad
\sum_{n=1}^{\infty}q_n=\infty.
$$

**Proof.** The chain rule gives
$\mathbb P(B_n)=\mathbb P(B_{n-1})(1-q_n)$, yielding the finite product. When all $q_n<1$, this product tends to zero if and only if the sum $-\sum_n\ln(1-q_n)$ diverges. For $0\le q<1$, we have $-\ln(1-q)\ge q$. If $\sum q_n<\infty$, then beyond some index $q_n\le1/2$ and $-\ln(1-q_n)\le2q_n$. The sums therefore converge or diverge together. Continuity from above of the countably additive measure gives

$$
\mathbb P\!\left(\bigcap_{N=1}^{\infty}B_N\right)
=\lim_{N\to\infty}\mathbb P(B_N),
$$

completing the proof.

After a step with $q_n=1$, conditional probabilities on events of probability zero are not needed for the conclusion. If countable additivity is replaced by finite additivity alone, the limiting equality cannot be used automatically. The precise limits of this extension are shown in Appendix E.

For defined $q_n<1$, introduce the cumulative quantity

$$
H_N=-\sum_{n=1}^{N}\ln(1-q_n).
$$

The result can then be written exactly as

$$
P_N=1-e^{-H_N}.
$$

This follows from the definition of $H_N$; it is not an exponential approximation. For $0<r<1$:

$$
P_N\ge r\quad\Longleftrightarrow\quad H_N\ge-\ln(1-r).
$$

In particular, the levels $50\%$, $95\%$, and $99\%$ correspond to $\ln2$, $\ln20$, and $\ln100$. The quantity $H_N$ is dimensionless; its definition does not attribute physical activity or duration to Nothing.

If a defined $q_n=1$ at a finite step, one may adopt the convention $H_N=\infty$ for that and all subsequent horizons. This convention does not require further $q_n$ to be defined on events of probability zero.

### 3.4. Limits of the Infinity Argument

Positivity of each individual chance is insufficient. For independent trials with $p_n=1/(n+1)^2$:

$$
\prod_{n=1}^{N}(1-p_n)
=\frac{N+2}{2(N+1)},\qquad
P_N=\frac{N}{2(N+1)}\longrightarrow\frac12.
$$

If, instead, all $A_n$ coincide with a single event $A$, repeated indexing does not create new independent possibilities: the probability of the union remains $\mathbb P(A)$.

A first success must be distinguished from repeated successes. Let $\mathbb P(\tau=n)=2^{-n}$ and $A_n=\{\tau=n\}$. Then $q_n=1/2$ for all $n$, so at least one success occurs almost surely. Yet the events are mutually exclusive, and there is exactly one success for each outcome.

A different standard condition is sufficient for infinitely many successes: pairwise independence of the events and divergence of $\sum_n\mathbb P(A_n)$. Indeed, for the number of successes $S_{m,N}$ in a fixed tail $m,\ldots,N$, the expectation $M_{m,N}$ tends to infinity, while $\operatorname{Var}(S_{m,N})\le M_{m,N}$. Hence

$$
\mathbb P(S_{m,N}=0)\le\frac{1}{M_{m,N}}\longrightarrow0.
$$

Every tail contains a success almost surely. The countable intersection of these events means that there are infinitely many successes. However, pairwise independence does not yield the finite formula in T1: for two independent fair bits $c_1,c_2$ and $c_3=c_1\oplus c_2$, the probability of at least one bit being one is $3/4$, not $7/8$.

### 3.5. Unknown Reachability

Suppose that a parameter $\Theta\in[0,1]$ is sampled once for the entire sequence and, conditional on $\Theta$, the trials are independent with success probability $\Theta$. Then

$$
P_N=1-\mathbb E[(1-\Theta)^N].
$$

By bounded convergence,

$$
P_\infty=1-\mathbb P(\Theta=0).
$$

A positive mean $\mathbb E[\Theta]>0$ is no substitute for positivity of $\Theta$ almost surely. A nonzero probability mass assigned to scenarios in which success is impossible throughout the sequence is not eliminated by an infinite number of trials.

For example, if $\mathbb P(\Theta=0)=0.2$ and $\mathbb P(\Theta=0.1)=0.8$, each attempt has unconditional probability $0.08$, but $P_\infty=0.8$. Independently resampling the parameter before every attempt produces a different joint distribution.

When the shared $\Theta$ is uniform on $[0,1]$, we have $P_N=N/(N+1)$. Success occurs almost surely after a finite number of trials, but the expected index of the first success is infinite:

$$
\mathbb E[\tau]
=\sum_{N=0}^{\infty}\mathbb P(\tau>N)
=\sum_{N=0}^{\infty}\frac{1}{N+1}=\infty.
$$

Thus, almost-sure reachability does not provide a universal finite mean waiting time.

### 3.6. T3. Countable Sampling and the Space of Possibilities

Let each $Z_n$ be uniformly distributed on $[0,1]$. For any $x$ fixed in advance:

$$
\mathbb P(\exists n:Z_n=x)
\le\sum_{n=1}^{\infty}\mathbb P(Z_n=x)=0.
$$

Independence is not required for this equality. Moreover, the set $\{Z_1,Z_2,\ldots\}$ is at most countable and cannot exhaust an uncountable interval.

With independent identically distributed sampling, any prespecified class of positive measure is visited almost surely. The same holds simultaneously for a countable family of such classes. In particular, independent uniform sampling is almost surely dense in $[0,1]$: it suffices to apply the result to a countable basis of the relative topology.

Density does not mean hitting every point or every measurable set of positive measure simultaneously. Once the sample has been obtained, its complement in $[0,1]$ has measure 1 and contains none of the sampled values. This set depends on the sample, highlighting the need to specify the quantifiers.

Thus, unbounded sampling may ensure visits to prespecified classes, but not the realization of everything conceivable. The number of successful indices, the number of distinct descriptions, and the number of physical instances must also be distinguished.

### 3.7. Finite Thresholds and Numerical Accuracy

For independent identically distributed trials, the minimum integer number of attempts attaining the level $r\in(0,1)$ is

$$
N_r=\left\lceil\frac{\ln(1-r)}{\ln(1-p)}\right\rceil,
\qquad 0<p<1.
$$

Take $p=10^{-10}$ as an illustrative parameter. It is not an estimate of the probability of the origin of life.

| Required probability | Minimum number of trials |
| --- | ---: |
| $50\%$ | 6 931 471 806 |
| $95\%$ | 29 957 322 735 |
| $99\%$ | 46 051 701 858 |

Minimality is checked on both sides: $P_{N_r-1}<r\le P_{N_r}$. For $N=10^{10}$, we obtain $P_N=0.632120558846952\ldots$. For every finite $N$, the probability of failure is positive, although machine rounding may yield $P_N=1.0$.

The expression $1-e^{-Np}$ approximates the Bernoulli formula. For

$$
\Delta_N=e^{-Np}-(1-p)^N>0
$$

the expansion $-\ln(1-p)-p=\sum_{k\ge2}p^k/k$ gives

$$
e^{-Np}(1-e^{-Np^2/2})
\le\Delta_N
\le e^{-Np}\frac{Np^2}{2(1-p)}
\le\frac{p}{2e(1-p)}.
$$

The first bound uses the lower bound $p^2/2$ on the logarithmic remainder. The second follows from the upper bound $p^2/[2(1-p)]$ and $1-e^{-x}\le x$; the last follows from $xe^{-x}\le1/e$.

The absolute error in success probability, the relative error in failure probability, and the accuracy of the integer threshold should be assessed separately. For large $N$, two success probabilities may both be close to one even when the corresponding failure probabilities differ substantially. For small $p$, calculation through the logarithm and exponential using numerically stable functions or increased precision avoids loss of significance. The precision is chosen for the particular calculation and checked by increasing it and examining adjacent thresholds.

## 4. Information, Memory, and the Preservation of Organization

### 4.1. Operational Definition of Functional Contribution

Let $S_n\in\mathcal X$ be the full state of a system, and let $E_n$ and $M_n$ be its components or observables representing the environment and memory. Registration may be specified by the rule

$$
M_{n+1}=U(M_n,E_n).
$$

Studying self-maintenance requires a measurable viability set $\mathcal V\subseteq\mathcal X$ within which organization is preserved. Given dynamics $F$, an initial distribution $\nu$, a horizon $h$, and an intervention $I$, define

$$
\Delta_{\mathcal V}(h;\nu,F,I)
=\mathbb P_0(S_h\in\mathcal V)
-\mathbb P_I(S_h\in\mathcal V).
$$

Both formulations use the same distribution before the intervention. A positive functional contrast means that this particular change to the information loop reduces the preservation of organization under the chosen conditions.

An intervention is specified as an admissible transformation, a stochastic kernel on the full state space, or a sequence of such operations with specified application times. For an adaptive intervention, the accessible history is defined. The mere existence of an observable $M=m(S)$ does not guarantee that it can be changed arbitrarily while everything else remains unchanged. The admissible operation must be specified explicitly.

If $S_0$ denotes the state before intervention, then $\Delta_{\mathcal V}(0)=0$. An immediate effect following the initial intervention is described by a separate state $\widetilde S_0$. The event $S_h\in\mathcal V$ characterizes the end of the horizon. Preservation throughout the interval requires an event defined over the entire trajectory; in the examples with an absorbing sector of lost organization, these criteria agree.

This conception of functional information is related to research on the causal contribution of correlations to self-preservation. In particular, the approach of Kolchinsky and Wolpert uses counterfactual interventions that alter the relations between a system and its environment. Its scope includes both living and nonliving systems.[^semantic]

### 4.2. A Minimal Finite Example

Consider a state $(E,M,V)\in\{0,1\}^3$ encoded as $s=4E+2M+V$. Set

$$
A=\{3,5\},\qquad B=\{1,7\},\qquad D=\{0,2,4,6\}.
$$

The distinguished family $\mathcal S_*$ consists of laws for which $F(3)=5$, $F(5)=3$, and the other six states transition into $D$. The sector $D$ is absorbing. One explicit member is

$$
F(E,M,V)=(1-E,\ E,\ V\mathbf1_{\{M\ne E\}}).
$$

There are $8^8$ three-bit laws in total. Within the family $\mathcal S_*$, six rows remain free, each with four admissible outputs, so

$$
|\mathcal S_*|=4^6=4096,\qquad
\frac{|\mathcal S_*|}{8^8}=\frac1{4096}.
$$

Let $a=\nu(A)$ and $b=\nu(B)$. If the intervention is performed once before the first transition, then for every $h\ge1$:

$$
P_0=a,\qquad P_{\mathrm{rand}}=\frac{a+b}{2},\qquad
P_{\mathrm{flip}}=b.
$$

Here rand denotes an independent fair overwrite of memory, and flip denotes its inversion. Starting on the working cycle, inversion destroys viability. Starting in $B$, it instead moves the state onto the cycle. The effect of information therefore depends on the initial measure and the protocol.

For inversions before each transition with indicators $\eta_n$, the general survival probability is

$$
\begin{aligned}
P_h={}&\mathbb P(S_0\in A,\eta_1=\cdots=\eta_h=0)\\
&+\mathbb P(S_0\in B,\eta_1=1,\eta_2=\cdots=\eta_h=0).
\end{aligned}
$$

If the errors are jointly independent and their entire vector is independent of $S_0$, then, for $\mathbb P(\eta_n=1)=\varepsilon_n$, we obtain

$$
P_h=[(1-\varepsilon_1)a+\varepsilon_1b]
\prod_{n=2}^{h}(1-\varepsilon_n).
$$

Appendix A contains the proof, counterexamples demonstrating insufficient independence, and formulas for biased and correlated overwrites.

### 4.3. The Measure on Mechanisms and the Measure on Observed Histories

When a law is chosen uniformly from all $8^8$ tables and an initial state is chosen independently and uniformly from the eight states, the event $F\in\mathcal S_*,\,S_0\in A$ has probability $1/16384$. This is not, however, the full probability of observing the sequences $3,5,3,5,\ldots$ and $5,3,5,3,\ldots$.

For these sequences, the conditions $F(3)=5$ and $F(5)=3$ are sufficient. The other six rows may have any outputs. There are $8^6$ such laws, so the full probability of the two histories in the three-bit ensemble is

$$
\frac{8^6}{8^8}\frac28=\frac1{256}.
$$

The measure on histories is the pushforward of the measure on law–initial-state pairs: the full preimage of the observed event is included. Grouping identical histories does not justify assigning equal weights afresh to all classes.

This distinction has causal significance. The laws

$$
F_1(E,M,V)=(1-E,E,V\mathbf1_{\{M\ne E\}}),\qquad
F_2(E,M,V)=(1-E,E,V)
$$

produce the same unperturbed history from state 3. However, inverting memory before the first transition causes the loss of $V=1$ only under $F_1$. Consequently, that history does not identify the causal necessity of memory. Identification requires interventions or information about transitions outside the visited cycle.

Similarly, relabeling a law must be distinguished from expanding a family to include all its relabeled variants. The former is a bijection and preserves the proportion under a uniform measure. The latter changes the selection criterion. Counts of labeled laws, observed sequences, and isomorphism classes describe different objects; the counts of laws and sequences are given in Appendix D.

### 4.4. Statistical Information and Functional Effect

Mutual information $I(E;M)$ characterizes statistical dependence. By itself, it does not determine the sign or magnitude of $\Delta_{\mathcal V}$. Inverting a binary register is a bijection and preserves $I(E;M)$, although it may alter the preservation of organization.

For a single inversion before the first transition and $h\ge1$, with a point-mass initial condition at state 3, mutual information is zero, but $\Delta_{\mathcal V}=1$. With a point-mass initial condition at state 1, it is also zero, while $\Delta_{\mathcal V}=-1$. For the distribution

$$
\nu=\frac12\delta_1+\frac14\delta_3+\frac14\delta_5
$$

we obtain

$$
I(E;M)=\frac52-\frac32\log_2 3
=\frac12\log_2\frac{32}{27}
\approx0.1225562489182657.
$$

An independent fair overwrite destroys this mutual information but, for this $\nu$, has zero contrast with respect to $V$. For these two interventions, the exact relations $\Delta I_{\mathrm{flip}}=0$ and $\Delta I_{\mathrm{rand}}=I(E;M)$ hold. The point is therefore that a single statistical quantity is insufficient to infer function, not that no mathematical relations exist.

### 4.5. Recovery and a Finite Reserve of Resilience

A limitation holds in the special three-bit architecture. If the working two-cycle contains one viable state with $E=0$ and one with $E=1$, and a single inversion from either phase is recovered from without leaving $V=1$, then the cycle and the two damaged states exhaust the entire viable sector. It follows that $F(\mathcal V)\subseteq\mathcal V$. Any subsequent intervention affecting only $M$ preserves $V=1$ from a viable initial state.

Thus, under these conditions, recovery from both phases excludes a nonzero contrast with respect to the same variable $V$. This is a limitation of a particular architecture, not a universal lower bound on the complexity of life.

Adding a readiness bit $W$ permits the construction of an automaton $(E,M,W,V)$ that survives a single inversion, recovers readiness on the next error-free step, and fails under two consecutive inversions. The full transition rule is given in Appendix B. Starting in the working mode, survival is equivalent to the absence of adjacent ones in the error sequence.

For independent inversions with probability $\varepsilon$:

$$
R_0=R_1=1,\qquad
R_h=(1-\varepsilon)R_{h-1}
+\varepsilon(1-\varepsilon)R_{h-2},\quad h\ge2.
$$

In particular, $R_2=1-\varepsilon^2$. For $0<\varepsilon\le1$ and $h\ge2$:

$$
R_h\le(1-\varepsilon^2)^{\lfloor h/2\rfloor}\longrightarrow0.
$$

The bit $W$ specifies distinguishable readiness states. Its physical cost and possible energetic implementation are not determined by the transition table alone.

### 4.6. A Provable Advantage of One Bit

Comparing memory with reactive behavior requires a shared environment and precisely specified resources for the competitors. Consider the system

$$
S_t=(G,\varphi_t,M_t,V_t),
$$

where $G,M_t,V_t\in\{0,1\}$ and $\varphi_t\in\{0,1,2\}$. There are 24 states in total. The bit $G$ is chosen uniformly once and remains fixed. The phase updates cyclically. Initially, $\varphi_0=0$ and $V_0=1$, while $M_0$ is fixed in advance independently of $G$.

The observation is $G$ in phase 0 and $\bot$ in phases 1 and 2. In phase 1, the controller's action must match $G$; otherwise, the system enters the absorbing sector $V=0$. Actions do not change the hidden bit or the phase, are not recorded by the environment, and are not returned to the controller as additional memory.

The reactive class is defined by

$$
a_t=f_t(O_t,U),
$$

where the functions are chosen in advance, and the entire random source $U$ is independent of $G$ and is not updated from observations. A shared random source for the entire history and dependence on the step index are permitted.

A controller with one bit records the visible $G$, retains it when $O_t=\bot$, and uses the register contents as its action. In the absence of damage, it passes every test.

For any positive number of tests and for the infinite horizon:

$$
\sup_{\rho\in\mathcal R}\mathbb P_\rho(\text{survival})=\frac12,
\qquad
\mathbb P_{\pi^*}(\text{survival})=1.
$$

The reason for the upper bound is straightforward. During tests, reactive actions depend only on $U$ and the step index. Their full vector is independent of $G$. Success requires the entire vector to consist of a single value matching $G$. The sum of the probabilities of the two constant vectors does not exceed one; averaging over the fair $G$ gives the bound $1/2$. A constant policy attains it. After its first write, the policy with memory has $M=G$ and attains one.

One bit is minimal for perfect performance within this class of finite controllers: a single internal memory state does not retain the past observation, whereas two states suffice. Under a nonuniform prior, the reactive optimum is $\max\{\mathbb P(G=0),\mathbb P(G=1)\}$.

With damage, the timing of an error matters. An inversion before observing the visible $G$ is corrected by writing; an inversion immediately before a test may cause failure. For the chosen policy, survival is determined by the absence of critical errors. Under dependent noise, their probabilities must be conditioned on prior survival. The optimum over all one-bit controllers requires a stronger freshness condition for the critical error relative to the entire past; the exact theorem and a counterexample under a weakened condition are given in Appendix C.

This formulation demonstrates the causal value of memory in a partially observable task. A physical model of self-maintenance additionally requires the costs of storage, reading, writing, recovery, and maintenance of the carrier itself.

## 5. Internal Time

### 5.1. The Order of Changes and Clock Readings

Once a realized structure has been specified, relations between its distinguishable states can be defined. A precedence relation or an admissible transition determines order but does not assign a magnitude to duration.

Metric time requires a clock subsystem $C$ and a calibration rule:

$$
\tau_C(q)=f_C(C(q)).
$$

Here $C(q)$ is the observable clock reading in the full state $q$. The clock must be suitable over the portion under study. A periodic reading requires the number of cycles to be recorded; a finite set of clock states does not provide an unbounded number of distinguishable readings.

The FZ thesis that time originates through changes means that temporal description is constructed from relations within the realized structure. It does not presuppose the motion of a ready-made object through an already existing external space. The index of formal possibilities in Section 3 and the internal time of the manifested system belong to different levels of description.

Relational description has specific physical implementations. Page and Wootters proposed describing subsystem dynamics through internal clock readings within a stationary description of the whole.[^pw] The experiment by Moreva and colleagues illustrates this mechanism using correlations between the polarizations of two photons.[^moreva] These results provide substantive ways to construct internal clocks; the ontological postulates of FZ require separate justification.

### 5.2. T4. A Common Rate and Reparameterization

Let all degrees of freedom of a closed system, including clocks, be described by

$$
\frac{dq_i}{ds}=K(s)F_i(q),\qquad K(s)>0.
$$

Assume that $K$ is continuous and strictly positive on the interval under consideration and that $F$ is locally Lipschitz on an open state domain. The statement concerns solutions that exist on this interval. Introduce

$$
u(s)=\int_{s_0}^{s}K(v)\,dv.
$$

**Statement.** On the image of the interval under consideration, the new variable $u$ describes the same sequence of states, with

$$
\frac{dq_i}{du}=F_i(q).
$$

If $C(q)$ is a continuously differentiable clock observable and

$$
F_C(q)=\nabla C(q)\cdot F(q)\ne0,
$$

then, locally,

$$
\frac{dq_i}{dC}=\frac{F_i(q)}{F_C(q)}.
$$

**Proof.** Positivity of $du/ds=K(s)$ ensures that the substitution is invertible on its range. The chain rule gives the first equality. The clock derivative is $dC/ds=K(s)F_C(q)$; dividing by it gives the second.

The common multiplier disappears from internal comparisons. Thus, a change acting equally on all dynamics and all internal clocks under these conditions does not, by itself, produce a measurable relative effect.

The result is local for the chosen clock. At its stopping or turning points, division by $F_C$ is not permitted. Nor does the result automatically extend to an external reference, unequal effects on subsystems, or changes in the rules of signal propagation.

Positivity of $K$ does not guarantee that the new time is unbounded. For $K(s)=e^{-s}$ and $s\ge0$:

$$
u(s)=1-e^{-s},\qquad 0\le u<1.
$$

Covering an unbounded range of $u$ requires $\int_0^\infty K(s)\,ds=\infty$ and existence of the solution on the necessary interval. An unattained boundary of the new parameter is not automatically an observable final instant.

### 5.3. A State-Dependent Coefficient

For the equation

$$
\frac{dq}{ds}=k(q,s)F(q)
$$

reparameterization of a chosen trajectory must be distinguished from uniqueness of the trajectory for given initial data.

If a $C^1$ trajectory is given and $k(q(s),s)$ is continuous and positive, then

$$
u(s)=\int_{s_0}^{s}k(q(v),v)\,dv
$$

removes the common multiplier along that trajectory. Uniqueness of the original problem is not required for this transformation.

For local uniqueness, it is sufficient that $F$ be locally Lipschitz and that $k$ be continuous and locally Lipschitz in $q$, uniformly in $s$ on compact subdomains. These are standard sufficient conditions; global existence must be checked separately.[^teschl]

Continuity and positivity alone are insufficient. Set $F(q)=1$, $q(0)=0$, and

$$
a(s)=1-e^{-s},\qquad
k(q,s)=e^{-s}+\sqrt{|q-a(s)|},\qquad s\ge0.
$$

Then two solutions of the same initial value problem are

$$
q_1(s)=1-e^{-s},\qquad
q_2(s)=1-e^{-s}+\frac{s^2}{4}.
$$

Substitution verifies both equalities. Along each solution, $u(s)=q(s)$, but the ranges differ: $[0,1)$ and $[0,\infty)$. Removing the common multiplier therefore does not resolve the question of the uniqueness and range of the history.

### 5.4. The Arrow of Time and the Recorded Past

The order of events, physical causality, thermodynamic asymmetry, and the experience of sequence are distinct. Causality requires specified interactions; a thermodynamic arrow requires dynamics, a macroscopic description, and conditions selecting a direction. In statistical physics, low-entropy conditions in the past play an essential role in explaining the observed asymmetry.[^lebowitz]

In FZ, the past is accessible through traces of earlier states in the present: records, memory, and structural correlations. Change, retention of its trace, and subjective experience of change are distinct requirements.

Reusing matter does not automatically restore a former world: matching the full state would also require the former relations, conditions, and records. However, a processual understanding of the past does not, by itself, rule out recurrence of states, reversible dynamics, or every possible model of time travel. Such a prohibition requires specific physical assumptions.

## 6. Nested Realities

### 6.1. The Realization Relation

If a world is realized by another system, an explanation of its structure includes the carrier. The question of the origin of the capacity for realization is transferred to the foundation of the chain. Nestedness is therefore compatible with the subject of FZ but does not remove the question of primary life.

The baseline scenario assumes well-foundedness: there is a foundation that is not a daughter system of another carrier in this chain. Uniqueness of such a foundation is not assumed to be proved; several independent branches are possible. An infinite chain without a minimal element requires a different formulation of postulate A7.

Nor does the primacy of a carrier imply the primacy of life on it without A5. If joint primary realization is not assumed, life might first appear in a daughter environment of a nonliving carrier.

The question of a conscious simulation contains an additional assumption about the relation between organization and subjective experience. Bostrom's conditional argument considers the possibility of conscious simulations under appropriate assumptions and does not establish the artificiality of our world as an observed fact.[^bostrom]

### 6.2. Compatibility of Carrier and Daughter-System Dynamics

Let $\mathcal X_p,\mathcal X_c$ be the state spaces of the carrier and the daughter system, $F_p,F_c$ their update maps, and $\pi:\mathcal X_p\to\mathcal X_c$ a projection onto the full internal state. The domain $D\subseteq\mathcal X_p$ identifies completed daughter steps.

For a constant number of carrier steps $m\ge1$, the required conditions are

$$
F_p^m(D)\subseteq D,\qquad
\pi(D)=\mathcal X_c,\qquad
\pi(F_p^m(x))=F_c(\pi(x)),\quad x\in D.
$$

Surjectivity ensures realization of the entire daughter model. Without it, only the dynamics on the image of the projection is realized. Equality at every $m$th step does not, by itself, establish that the internal state is unchanged in between.

For variable positive finite delays, specify $m:D\to\{1,2,\ldots\}$ and the conditions

$$
F_p^{m(x)}(x)\in D,\qquad
\pi(F_p^{m(x)}(x))=F_c(\pi(x)),
$$

$$
\pi(F_p^j(x))=\pi(x),\qquad 0\le j<m(x).
$$

The recursion $x_{n+1}=F_p^{m(x_n)}(x_n)$ gives $\pi(x_{n+1})=F_c(\pi(x_n))$. Induction shows that the daughter sequence agrees with its own dynamics $F_c$; between completed steps, the full internal projection is constant.

### 6.3. An Explicit Realization of Delays

Take any finite daughter automaton $F_c$ and a positive integer delay $d(c)$ for each state. The carrier states are

$$
\mathcal X_p=\{(c,r):c\in\mathcal X_c,\ r\in\{0,\ldots,d(c)-1\}\}.
$$

Set $\pi(c,r)=c$, $D=\{(c,0):c\in\mathcal X_c\}$, and

$$
F_p(c,r)=
\begin{cases}
(c,r+1),&r+1<d(c),\\
(F_c(c),0),&r+1=d(c).
\end{cases}
$$

Before the counter reaches its boundary, only $r$ changes. After $d(c)$ steps, one daughter transition is applied. Applying the law does not necessarily change the daughter state: $F_c(c)=c$ is possible.

**Fixed points.** For this construction,

$$
\operatorname{Fix}(F_p)
=\{(c,0):d(c)=1,\ F_c(c)=c\}.
$$

In the first branch of the rule, the counter increases. In the second, the equality $(F_c(c),0)=(c,r)$ requires $r=0$ and $F_c(c)=c$, while the transition condition gives $d(c)=1$. The reverse inclusion follows by substitution.

**Cycles.** A daughter cycle of minimal period $\ell$ with states $c_0,\ldots,c_{\ell-1}$ corresponds to a unique carrier cycle up to its initial phase. Its minimal period is

$$
L_p=\sum_{i=0}^{\ell-1}d(c_i).
$$

Over each $c_i$, all pairs $(c_i,0),\ldots,(c_i,d(c_i)-1)$ are visited in sequence. No pair repeats before the return. Conversely, every carrier cycle crosses the counter boundary and projects onto a daughter cycle. This establishes a bijection between the cycles.

If a daughter state is fixed but $d(c)>1$, the carrier traverses a counter cycle while the projection remains constant. If $d(c)=1$, the full state is fixed. Thus, an unchanging subsystem and an unchanging carrier as a whole are distinct.

### 6.4. Pauses and Accessible History

For an autonomous deterministic carrier, $F_p(x_*)=x_*$ implies $F_p^n(x_*)=x_*$ for all $n$. Resumption from a fully fixed state would require an external input, a change in the law, or an additional changing variable.

In the delay construction, waiting ends because the carrier counter continues to change. If the full daughter projection, including memory and clocks, remains constant, no record of the duration of this waiting is created within it. This is a statement about informational accessibility. An external reference, subsequent signals, or access to other variables may make the delay distinguishable.

Daughter rules may differ from carrier rules, but their realization requires resources and a mapping of states. It neither establishes the consciousness of a daughter observer nor provides evidence that our Universe pauses.

### 6.5. Condensation and Levels of Organization

In FZ, condensation means the acquisition of more definite rules, constraints, and stable forms of organization. The term describes a possible sequence of specifications. It does not imply a necessary increase in physical density or complexity: a complex carrier may realize very simple daughter dynamics.

The number of levels, their resources, admissible transformations, and the criterion of complexity must be specified in a concrete model. The possibility of a nested finite automaton does not prove the physical existence of an infinite hierarchy.

## 7. From Formal Success to Realization

Probability theorems establish results within a specified sample space. Applying them to primary life requires three bridging justifications: a substantive definition of the successful class, its reachability under the chosen rules, and the correspondence between formal success and physical realization.

The first question requires the construction of configurations with the stated functions. The second requires a measure or a dynamical rule; the size of the set of descriptions does not determine either automatically. The third requires a bridging hypothesis:

**$H_R$.** A successful outcome of the formal procedure corresponds to the actual realization of a foundation and a primary organization of life.

Accepting $H_R$ permits a physical interpretation of the conditional probabilistic conclusion. Without it, what has been proved is a result about the formal model.

The logical reason for this separation is straightforward. Let a system of statements $T$ contain no realization predicate $R$. If $T$ has a model, extending its language by a new predicate permits different interpretations of $R$, including an empty one, without changing the truth of the previous statements. Consequently, the existence of a realized object cannot be inferred from the fragment $T$ alone. Bridging propositions are needed. This observation concerns the specified formal fragment and does not prohibit a mathematical description of physics.

The existence of observers shows that the observed viable history is realized. By itself, it does not determine a route through PND, a particular measure, an infinity of possibilities, or the necessity of the joint primary emergence of a foundation and consciousness. Choosing between explanations requires distinguishable consequences.

Invariance under relabeling likewise does not determine a unique ontology. The statements “at least one successful object is realized” and “all successful objects are realized” can both be invariant, yet differ in strength. A multiplicity of primary manifestations remains a separate scenario.

## 8. Testability and Directions for Development

### 8.1. Status of the Main Propositions

| Proposition | Basis and status |
| --- | --- |
| Joint primary realization of a foundation and life | MSCP postulate, A5 |
| Positive reachability of primary life | A required assumption, not yet a calculated physical quantity |
| Almost-sure first success | Conditional result T1–T2 |
| Limits on the realization of all possibilities | Result T3 and the distinction between quantifiers |
| Causal value of memory | An exact theorem in a specified finite task |
| Recovery after damage | A property of specified automata and noise protocols |
| Internal delays in a daughter system | Explicit construction and proof |
| Unobservability of a common multiplier of the entire dynamics | T4 over the corresponding range and with suitable clocks |
| Physical realization of formal success | Bridging hypothesis $H_R$ |
| Presence of subjective experience | An additional hypothesis |

### 8.2. A Physically Distinguishable Extension

A common multiplier of all local processes produces no relative signal under the conditions of T4. A testable extension must change an observable relation or introduce an accessible independent reference.

For example, one may consider a hypothetical coupling of frequencies to a parameter $\chi$:

$$
\nu_i=\nu_i^{(0)}(1+\alpha_i\chi).
$$

The normalized ratio is then

$$
R_{ij}
=\frac{\nu_i/\nu_j}{\nu_i^{(0)}/\nu_j^{(0)}}
=\frac{1+\alpha_i\chi}{1+\alpha_j\chi}.
$$

For small $|\alpha_i\chi|,|\alpha_j\chi|$:

$$
\ln R_{ij}\approx(\alpha_i-\alpha_j)\chi.
$$

If the coefficients are equal, the ratio does not change. If they differ, a candidate measurable signal arises. Comparisons of optical frequency ratios are used in studies of possible variation in fundamental constants; they illustrate a way to formulate a measurement, rather than confirming the hypothesis of $\chi$.[^godun]

A prediction requires the nature of $\chi$, its law of change, the coupling coefficients, the signal form, and its differences from known influences to be specified in advance. Freely fitting these quantities after observation does not ensure empirical distinguishability.

### 8.3. Main Research Tasks

**Configuration space and measure.** It is necessary to define what counts as one possible primary structure, which descriptions are equivalent, and why the chosen measure has physical meaning. Nonemptiness of the successful class, its positive measure, and reachability are distinct problems. Uniformity over all possibilities cannot be silently assumed on an infinite space.

**Self-maintenance and resources.** The finite tasks need to be extended to systems that maintain their own carrier with limited resources. The costs of memory and recovery, damage to the information source, and environmental changes should be included. The criterion for comparing controllers must be fixed before the result is analyzed.

**Time and physical structure.** What is needed is a construction of clocks, a domain in which they are suitable, a comparison of different clock subsystems, and a physical interpretation of relations between events. Metric structure, causality, and the thermodynamic arrow cannot be reduced to the introduction of a single index.

**Consciousness.** If subjective experience is attributed to primary life, an additional criterion or bridging principle is required. Functional storage of a bit does not establish such a criterion.

**Nestedness.** Constraints on realization depth, memory, computational and physical resources, errors, and the observations accessible to daughter systems should be investigated.

**Empirical consequences.** A physical specification must define a testable parameter range, a null model, and the required measurement precision and stability. The absence of a signal constrains the particular extension; detecting a deviation requires comparison with alternative explanations.

## 9. Conclusion

FZ treats primary life and its foundation as a proposed joint self-consistent manifestation. Internal changes admit a temporal description; registration and memory create a history accessible to the system. Nested realities extend the realization relation while retaining the question of a primary foundation.

The mathematical content takes the form of conditional statements. An almost-sure first success requires sufficient cumulative conditional accessibility of the successful class. An infinite number of possibilities alone is insufficient. The causal contribution of memory is assessed through specified interventions and comparisons of controllers in a shared environment. Recovery has precise limits that depend on the architecture and the noise. A common multiplier of the full dynamics is removed by internal comparison with clocks under the conditions of T4; an observable effect requires additional structure.

The finite constructions presented here provide concrete objects for further investigation and reproducible checks. The central task in the physical development of FZ is to justify the space of realizable primary structures, their reachability, and hypothesis $H_R$. This justification must connect the formal results to primary life and yield consequences that distinguish competing explanations.

[^noether]: Emmy Noether, “Invariante Variationsprobleme,” *Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen, Mathematisch-Physikalische Klasse* (1918): 235–257. English translation by M. A. Tavel, “Invariant Variation Problems,” https://arxiv.org/abs/physics/0503066.

[^durrett]: Rick Durrett, *Probability: Theory and Examples*, 5th ed. (Cambridge: Cambridge University Press, 2019), §§1.1 and 2.3. Author’s version: https://sites.math.duke.edu/~rtd/PTE/PTE5_011119.pdf.

[^semantic]: Artemy Kolchinsky and David H. Wolpert, “Semantic Information, Autonomous Agency, and Nonequilibrium Statistical Physics,” *Interface Focus* 8 (2018): 20180041, https://doi.org/10.1098/rsfs.2018.0041. Author’s version: https://arxiv.org/abs/1806.08053.

[^pw]: Don N. Page and William K. Wootters, “Evolution without Evolution: Dynamics Described by Stationary Observables,” *Physical Review D* 27 (1983): 2885–2892, https://doi.org/10.1103/PhysRevD.27.2885.

[^moreva]: Ekaterina Moreva et al., “Time from Quantum Entanglement: An Experimental Illustration,” *Physical Review A* 89 (2014): 052122, https://doi.org/10.1103/PhysRevA.89.052122.

[^teschl]: Gerald Teschl, *Ordinary Differential Equations and Dynamical Systems*, Graduate Studies in Mathematics 140 (Providence, RI: American Mathematical Society, 2012), §2.2. Author’s version: https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf.

[^lebowitz]: Joel L. Lebowitz, “From Time-Symmetric Microscopic Dynamics to Time-Asymmetric Macroscopic Behavior: An Overview” (2007), https://arxiv.org/abs/0709.0724.

[^bostrom]: Nick Bostrom, “Are You Living in a Computer Simulation?” *The Philosophical Quarterly* 53, no. 211 (2003): 243–255, https://doi.org/10.1111/1467-9213.00309. Author’s text: https://simulation-argument.com/simulation.pdf.

[^godun]: R. M. Godun et al., “Frequency Ratio of Two Optical Clock Transitions in 171Yb+ and Constraints on the Time Variation of Fundamental Constants,” *Physical Review Letters* 113 (2014): 210801, https://doi.org/10.1103/PhysRevLett.113.210801. Author’s version: https://arxiv.org/abs/1407.0164.

## Appendix A. A Three-Bit Model and the Causal Effect of Interventions

The appendices provide complete formulations and proofs for finite models of memory, recovery, observed histories, and symmetries, together with counterexamples that clarify the role of countable additivity. Probabilities in Appendices A–D are understood in the standard countably additive sense. Appendix E explicitly changes this assumption.

### A.0. General Notation and Comparison Protocol

For a finite state space $\mathcal X$, a law $F:\mathcal X\to\mathcal X$ specifies discrete transitions. The initial state $S_0$ has distribution $\nu$. The viability set $\mathcal V\subseteq\mathcal X$ specifies the chosen survival criterion. All the automata presented here use a binary indicator $V$, with $\mathcal V=\{V=1\}$.

An intervention is specified by a transformation of the full state or by a stochastic rule with a stated application time. The baseline and modified dynamics begin from the same pre-intervention measure. Their functional contrast at horizon $h$ is

$$
\Delta_{\mathcal V}(h;\nu,F,I)
=\mathbb P_0(S_h\in\mathcal V)
-\mathbb P_I(S_h\in\mathcal V).
$$

A positive value indicates a reduction in survival probability under the given intervention. If $S_0$ is the pre-intervention state, then $\Delta_{\mathcal V}(0)=0$; when needed, the state immediately after the initial intervention is denoted by $\widetilde S_0$. In formulations where the sector $V=0$ is absorbing and interventions modify memory alone, survival at the end of the horizon is equivalent to maintaining $V=1$ at every preceding step. The nonabsorbing case is treated separately in B.1.

The symbol $\oplus$ denotes addition of bits modulo two; $\mathbf 1_E$ is the indicator of event $E$; and $\delta_s$ is the point mass at state $s$. An empty product equals 1. Sets denoted by the same letter in different appendices are defined anew in their respective formulations.

The finite automata examine specific functional properties. They do not determine a measure of primary life, a self-assembly mechanism, physical realizability, or subjective experience.

### A.1. State Space and the Distinguished Family

A state consists of three bits $(E,M,V)$: $E$ denotes the phase of a changing environment, $M$ stores the preceding phase, and $V$ indicates the preservation of the chosen organization. Consider all deterministic transition tables

$$
F:\{0,1\}^3\longrightarrow\{0,1\}^3.
$$

There are eight states, and eight outputs are available for each of the eight rows of the table. The number of tables is therefore exactly

$$
|\mathcal C_3|=8^8=16\,777\,216.
$$

Define the subfamily $\mathcal S_*$ by four verifiable requirements:

1. State $(0,1,1)$ transitions to $(1,0,1)$.
2. State $(1,0,1)$ transitions to $(0,1,1)$.
3. From either of the other two states with $V=1$, the next step takes the system into the sector $V=0$.
4. From each of the four states with $V=0$, the next step also has $V=0$.

On the distinguished two-step cycle, $M_{n+1}=E_n$, the environment changes, and $V=1$ is maintained. Changing only the memory bit on the cycle leads to $V=0$ at the next step. This establishes a causal dependence of the regime's persistence on compliance with the specific alignment rule $M=1-E$. Here, “alignment” denotes this relation between the bits, rather than their equality.

One explicit member is specified by the formulas

$$
E_{n+1}=1-E_n,\qquad M_{n+1}=E_n,
$$

$$
V_{n+1}=V_n\,\mathbf 1_{\{M_n\ne E_n\}}.
$$

The indicator equals one when the condition in braces holds, and zero otherwise.

Counting the family is straightforward: two rows of the table are fully fixed; each of the remaining six allows any of the four outputs with $V=0$. Hence

$$
|\mathcal S_*|=4^6=4096,\qquad
\frac{|\mathcal S_*|}{|\mathcal C_3|}=\frac1{4096}.
$$

**The initial state matters.** The fraction $1/4096$ refers to laws $F$ satisfying all four requirements. If a configuration also includes an independently and uniformly chosen initial state $s_0$, only two of the eight states lie in the regime. For the specified family of pairs $(F,s_0)$ whose initial state lies on the cycle,

$$
\mathbb P(F\in\mathcal S_*,\,s_0\text{ on the cycle})
=\frac1{4096}\frac28=\frac1{16384}.
$$

All $4096\cdot2=8192$ qualifying pairs $(F,s_0)$ generate exactly two distinct sequences of full three-bit states on the distinguished cycle: $3,5,3,5,\ldots$ and $5,3,5,3,\ldots$, where a state is encoded by the number $4E+2M+V$. If phase shifts are additionally identified, these constitute one cycle. The number of laws, the number of law–initial-state pairs, the number of sequences, and the number of cycles up to phase are therefore different quantities.

**The distribution for the memory experiment is specified separately.** Denote the cycle by $A=\{3,5\}$ and the other two states with $V=1$ by $B=\{1,7\}$. Let the initial measure $\nu$ before the intervention be arbitrary, with $a=\nu(A)$ and $b=\nu(B)$. The remaining mass lies in $V=0$. For any $F\in\mathcal S_*$ at a one-step horizon,

$$
\mathbb P_0(S_1\in\mathcal V)=a,
$$

$$
\mathbb P_{\mathrm{rand}}(S_1\in\mathcal V)=\frac{a+b}{2},\qquad
\mathbb P_{\mathrm{flip}}(S_1\in\mathcal V)=b.
$$

Here, rand is a single overwrite of $M$ with an independent fair bit before the first transition, and flip is a single flip of $M$; the intervention preserves $E$ and $V$. Consequently,

$$
\Delta_{\mathcal V}^{\mathrm{rand}}(1)=\frac{a-b}{2},\qquad
\Delta_{\mathcal V}^{\mathrm{flip}}(1)=a-b.
$$

**Proof.** Without intervention, exactly the states in $A$ survive the step. An overwrite places each viable state with probability $1/2$ in $A$ and with probability $1/2$ in $B$. A flip interchanges $A$ and $B$. Neither intervention permits escape from the sector $V=0$. Summing the masses yields the formulas. A negative value when $b>a$ means that the intervention corrects more mismatches than it creates; the sign is not determined by the label “memory” alone.

| Initial distribution before intervention | No intervention | Memory overwrite | Memory flip |
| --- | --- | --- | --- |
| Uniform on the cycle $A$ | $1$ | $1/2$ | $0$ |
| Uniform on all eight states | $1/4$ | $1/4$ | $1/4$ |
| Uniform on $B$ | $0$ | $1/2$ | $1$ |

In the first row, the losses are $1/2$ and $1$; in the second, both losses are zero. A conditional experiment starting on the cycle differs from choosing an initial state uniformly over the entire space. At any later horizon $h\ge1$, the results remain the same for a single initial intervention: a state that enters the cycle remains there, while the sector $V=0$ absorbs the other states.

For a uniform initial distribution on the cycle, a flip does not erase the Shannon mutual information between the environment and memory: before the flip, $M=1-E$; afterward, $M=E$; and in both cases either value completely determines the other when the phases are equiprobable. The mutual information equals one bit in both cases. What is disrupted is the correspondence used by the fixed transition law. Thus, $\Delta_{\mathcal V}$ measures the effect of a specific intervention in the given dynamics and is not a count of lost information bits. This distinction is necessary for interpreting functional contrast.

**Scope of the example.** This is a finite regulator with synchronized states. Its two-phase clock indicates the phase, rather than an unbounded count of elapsed cycles. The specified regime neither recovers after a memory error nor attracts the other states. On the cycle itself, $M=1-E$, so memory is predictable from the current phase; its causal involvement in the chosen table does not yet establish its indispensability as a separate computational resource. Self-correction, resource exchange, reproduction, evolution, and subjective experience are not constructed here. The example is therefore not identified with primary life $L_0$ and does not prove that the class of full-fledged MSCP is nonempty.

**Repeated interventions constitute a separate experiment.** The preceding $P_0$, $P_{\mathrm{rand}}$, and $P_{\mathrm{flip}}$ refer to a single intervention before the first transition. If the indicators of flips before the transitions are jointly independent, their entire vector is independent of the initial state $S_0$, and each flip has probability $\varepsilon$, then, for any law in the distinguished family and any $h\ge1$,

$$
P_h=\big[(1-\varepsilon)a+\varepsilon b\big]
(1-\varepsilon)^{h-1}.
$$

The first transition preserves mass $a$ without a flip and mass $b$ with a flip. All surviving states lie on the cycle $A=\{3,5\}$; at every subsequent step, a flip takes them to a state from which the ensuing transition sets $V$ to zero. There is no return from the absorbing sector. When $h=1$, the subsequent factor is understood as an empty product equal to 1, including when $\varepsilon=1$.

Under the same independence assumptions, but with different flip probabilities $\varepsilon_n$,

$$
P_h=\big[(1-\varepsilon_1)a+\varepsilon_1b\big]
\prod_{n=2}^{h}(1-\varepsilon_n).
$$

A fresh independent uniform overwrite of the bit before each transition gives

$$
P_h=\frac{a+b}{2^h}.
$$

Flipping the bit before every transition gives $P_1=b$ and $P_h=0$ for $h\ge2$. By contrast, a single flip before the first transition gives $P_h=b$ for all $h\ge1$. This separates the effect of an isolated intervention from resilience to repeated errors.

### A.2. Dependent Noise and Coarse-Grained Dynamics

Let $\eta_n\in\{0,1\}$ indicate a memory flip before transition $n$. For any $F\in\mathcal S_*$, any initial state, and any error schedule, the following pathwise identity holds for $h\ge1$:

$$
V_h=
\left[
\mathbf 1_{\{S_0\in A,\ \eta_1=0\}}
+\mathbf 1_{\{S_0\in B,\ \eta_1=1\}}
\right]\prod_{n=2}^{h}\mathbf 1_{\{\eta_n=0\}}.
$$

The two summands are mutually exclusive. The first describes preservation of the correct initial alignment; the second describes correction of the alignment by the first flip. After the first successful transition, the system lies on the cycle $A$; any subsequent flip causes entry into the absorbing sector. Consequently, with arbitrary dependence between the initial state and errors,

$$
P_h=
\mathbb P(S_0\in A,\eta_1=\cdots=\eta_h=0)
+
\mathbb P(S_0\in B,\eta_1=1,\eta_2=\cdots=\eta_h=0).
$$

The product of probabilities in A.1 follows if the errors are jointly independent and the entire error vector is independent of $S_0$. Knowing only the marginal probability of each flip is insufficient. For example, with a uniform initial distribution on $A\cup B$ and $\eta_1=\mathbf 1_{\{S_0\in B\}}$, the first flip corrects every incorrectly aligned initial state: $P_1=1$. The independent-noise formula with the same $a=b=\varepsilon_1=1/2$ would give $1/2$, but its assumptions are violated here.

Even pairwise independence of $S_0,\eta_1,\eta_2$ is insufficient. Take independent fair bits $\eta_1,\eta_2$, and set $S_0=3$ if they are equal, and $S_0=1$ otherwise. Each error separately is independent of the initial state, but their entire vector is dependent on it. The actual probability is $P_2=1/2$, whereas the independent formula would give $1/4$.

Under independent external noise, the dynamics of the three state groups $A,B,D$ has the exact matrix

$$
Q(\varepsilon_n)=
\begin{pmatrix}
1-\varepsilon_n&0&\varepsilon_n\\
\varepsilon_n&0&1-\varepsilon_n\\
0&0&1
\end{pmatrix}.
$$

For a row vector of masses $(p_A,p_B,p_D)$, the next vector is $(p_A,p_B,p_D)Q$. This is not an approximation: the transition probabilities between groups are identical for all initial states within each group. After the first transition, the mass of $B$ is zero, which directly yields the original formula for repeated interventions.

### A.3. Biased Overwrites and Temporal Correlations

Now memory is replaced with a bit $\xi_n$ before each transition, rather than flipped. Suppose the bits are jointly independent, their entire vector is independent of $S_0$, and $\mathbb P(\xi_n=1)=q_n$. Introduce the masses of the viable initial phases,

$$
\alpha=\nu(\{1,3\}),\qquad
\beta=\nu(\{5,7\}),\qquad
\alpha+\beta=a+b.
$$

Let $\mathcal O_h=\{n:1\le n\le h,\ n\text{ odd}\}$ and $\mathcal E_h=\{n:1\le n\le h,\ n\text{ even}\}$. Survival when $E_0=0$ requires the overwrite sequence $1,0,1,0,\ldots$, while $E_0=1$ requires the opposite sequence. Hence

$$
\begin{aligned}
P_h={}&\alpha\prod_{n\in\mathcal O_h}q_n
\prod_{n\in\mathcal E_h}(1-q_n)\\
&+\beta\prod_{n\in\mathcal O_h}(1-q_n)
\prod_{n\in\mathcal E_h}q_n.
\end{aligned}
$$

The formula applies to the entire family $\mathcal S_*$: all successful transitions follow the two fixed rows of the cycle. For arbitrary biased overwrites and a general horizon, the preceding masses $a,b$ are insufficient. For example, when $q_1=1$, the initial measures $\delta_3$ and $\delta_5$ have the same $a=1,b=0$, but give $P_1=1$ and $P_1=0$, respectively.

If $q_n=q$, then, for an even horizon $h=2m$, $m\ge1$,

$$
P_{2m}=(a+b)[q(1-q)]^m
\le\frac{a+b}{2^{2m}}.
$$

When $a+b>0$, the unique maximum among these independent stationary overwrites occurs at $q=1/2$. This conclusion cannot be extended to all horizons or all forms of temporal dependence. For odd $h=2m+1$, $m\ge0$,

$$
P_{2m+1}=[q(1-q)]^m[\alpha q+\beta(1-q)].
$$

When $m=0$, the first factor is understood as an empty product equal to 1, including at $q=0$ and $q=1$; that is, $P_1=\alpha q+\beta(1-q)$. With $\nu=\delta_3$ and $h=3$, choosing $q=2/3$ gives $4/27>1/8$, where the latter value is obtained at $q=1/2$.

**A general random source specified in advance.** Now suppose the entire vector $(\xi_1,\ldots,\xi_h)$ is independent of $S_0$, but its coordinates may have arbitrary dependence. Denote the probabilities of the two required alternating sequences by $r_{10}$ and $r_{01}$. For $h\ge1$, the corresponding events are mutually exclusive, so

$$
P_h=\alpha r_{10}+\beta r_{01}
\le\max(\alpha,\beta)(r_{10}+r_{01})
\le\max(\alpha,\beta).
$$

The bound is attained by a deterministic alternating sequence chosen for the more probable initial phase. Thus, the maximum over all such schedules chosen in advance is $\max(\alpha,\beta)$. If, instead, the intervention has access to the current $E$ and always writes $M=1-E$, it gives $\alpha+\beta$: this is a different class of available information.

An example with a schedule that depends on the step number requires an explicit specification of the comparison class. In Appendix C, a clock and a shared random source are available to the reactive class.

### A.4. Mutual Information and Functional Contrast

Let $\Delta I=I(E_0;M_0)-I(E_0;\widetilde M_0)$ be measured in bits. For a memory flip, $\Delta I=0$ under any initial measure, because a flip is a bijection. For an independent fair overwrite, $\widetilde M_0$ is independent of $E_0$, so $\Delta I=I(E_0;M_0)$. These identities already show why the three quantities $I,\Delta I,\Delta_{\mathcal V}$ cannot be described as fully independent or “orthogonal.”

The correct conclusion is different: neither $I$ nor $\Delta I$ uniquely determines the functional effect $\Delta_{\mathcal V}$ without specifying the distribution, dynamics, criterion, and intervention. The following examples use $\nu(V=1)=1$ and any $h\ge1$:

| Initial distribution | Intervention | $I$ before intervention | $\Delta I$ | $\Delta_{\mathcal V}$ |
| --- | --- | --- | --- | --- |
| $(\delta_3+\delta_5)/2$ | Flip | $1$ | $0$ | $1$ |
| $\delta_3$ | Flip | $0$ | $0$ | $1$ |
| $\delta_1$ | Flip | $0$ | $0$ | $-1$ |
| $\delta_1/2+\delta_3/4+\delta_5/4$ | Fair overwrite | $\frac52-\frac32\log_2 3$ | $\frac52-\frac32\log_2 3$ | $0$ |
| $(\delta_1+\delta_7)/2$ | Fair overwrite | $1$ | $1$ | $-1/2$ |

In the fourth row, the joint probabilities are $p_{00}=1/2,p_{01}=p_{10}=1/4,p_{11}=0$. Both marginal entropies equal $2-\frac34\log_2 3$, and the joint entropy is $3/2$. Consequently,

$$
I(E_0;M_0)=\frac52-\frac32\log_2 3
=\frac12\log_2\frac{32}{27}
\approx0.122556248918.
$$

Zero mutual information under a point-mass distribution reflects the absence of statistical uncertainty; it does not mean that physically changing a fixed control bit has no effect on the transition. Conversely, one bit of correlation may correspond precisely to the wrong alignment for the chosen law. Functional contrast and the number of information bits therefore have different definitions and units.


### A.5. Choice of Ensemble and Measure

The same criterion from A.1 yields different fractions under different ensembles chosen in advance:

| Uniform ensemble of laws | Total number of laws | Fraction satisfying the four requirements |
| --- | --- | --- |
| All three-bit tables | 16 777 216 | $1/4096$ |
| $E'=1-E$, $M'=E$ fixed in advance | 256 | $1/256$ |
| Preservation of the sector $V=0$ additionally fixed in advance | 16 | $1/16$ |

These are not three estimates of a single unknown physical constant. They are three different probability models with different assumptions.

For the countable union of all finite spaces $\mathcal C_K$, one may, for example, assign size $K\ge1$ the weight

$$
w_K=\frac1{K(K+1)},\qquad \sum_{K=1}^{\infty}w_K=1,
$$

and choose a table uniformly within each $\mathcal C_K$. At $K=3$, the weight is $1/12$. The mass of the particular subfamily of laws constructed here is then

$$
\mu(\mathcal S_*)=\frac1{12}\frac1{4096}=\frac1{49152}.
$$

When an independent uniform initial state is added, the mass of the corresponding pairs $(F,S_0)$ with $F\in\mathcal S_*$ and $S_0\in A$ is $1/196608$, including the weight assigned to choosing size $K=3$. For any broader measurable class containing this subfamily, these numbers provide lower bounds. Inclusion of this family in the class of actual life has not been proved.

If the size distribution is instead chosen as $w_K=2^{-K}$, the mass of the same subfamily of laws is $1/32768$. Such a distribution can be obtained, for example, from a prefix code: first $K-1$ ones and one zero, followed by $K2^K$ bits specifying the table. The prefix property makes the weighting mathematically admissible, but not physically mandatory.

There is no uniform countably additive probability on all elements of a countably infinite set: a common positive weight gives an infinite sum, whereas a zero weight gives a zero sum. A measure based on size or description length therefore always incorporates chosen preferences. Relabeling bits, changing descriptions, and passing to isomorphism classes also require an explicit counting rule.

### A.6. The Probability of a History and the Probability of a Mechanism

The number $1/196608$ above refers to the event $K=3,F\in\mathcal S_*,S_0\in A$ in the space of size, law, and initial state. It is not the full probability of observing one of the two sequences $3,5,3,5,\ldots$ and $5,3,5,3,\ldots$.

Indeed, to generate these sequences, a law need only satisfy the two conditions $F(3)=5,F(5)=3$. The other six rows may have any of the eight outputs. There are $8^6=262144$ such laws, rather than $4^6=4096$. With a uniform choice of law and an independent uniform initial state within the three-bit ensemble,

$$
\mathbb P(\text{one of the two cyclic sequences})
=\frac{8^6}{8^8}\frac28=\frac1{256}.
$$

In the mixture over sizes with $w_3=1/12$, retaining the label $K=3$ in the description of the observed history, the mass of the corresponding event is

$$
\frac1{12}\frac1{256}=\frac1{3072}
=64\cdot\frac1{196608}.
$$

The difference arises from properties of the law outside the visited cycle. For example,

$$
F_1(E,M,V)=(1-E,E,V\mathbf 1_{\{M\ne E\}}),
\qquad
F_2(E,M,V)=(1-E,E,V).
$$

Starting from 3, both produce the same infinite unperturbed history. However, an initial memory flip causes failure at the next step under $F_1$, while $F_2$ preserves $V=1$. Thus, this history does not identify the causal effect of the intervention: that requires information about transitions outside the visited states or interventions themselves.

The measure on histories is the pushforward of the measure on pairs: the probability of a set of sequences equals the mass of its full preimage. Identifying identical sequences does not mean that the original pairs or possible mechanisms should be assigned equal probabilities anew.

## Appendix B. Recovery After Errors

### B.1. A Limitation of the Three-Bit Construction

The following statement concerns the specific architecture $(E,M,V)$; it does not establish a universal lower bound on the complexity of life or of any controller.

Let $\mathcal V=\{V=1\}$, and suppose a two-phase regime is given by

$$
A=\{a_0,a_1\},\qquad a_e=(e,m_e,1),\qquad
F(a_0)=a_1,\quad F(a_1)=a_0.
$$

Suppose that, after a single memory flip from either of the two states of the regime, the subsequent dynamics $F$ without further interventions returns the state to $A$ in finite time without leaving $\mathcal V$. Then

$$
\mathcal V=A\ \sqcup\ \tau_{\rm flip}(A),
\qquad F(\mathcal V)\subseteq\mathcal V.
$$

Indeed, $A$ contains one state for each $E$, and their memory-flipped counterparts are the other two states with $V=1$. Within the regime, the next step preserves viability by invariance; from either error state, it preserves viability by the recovery assumption. This covers all four viable states.

Any intervention modifying only $M$ leaves the state in $\mathcal V$. Consequently, for any initial distribution with $\nu(\mathcal V)=1$, every sequence of such interventions, including adaptive ones, preserves $V=1$, and $\Delta_{\mathcal V}=0$. If $D=\{V=0\}$ is additionally absorbing, this zero contrast holds for any $\nu$. Without the latter condition, it cannot be extended to initial states in $D$.

The statement does not rule out effects of memory on other characteristics. For example, with $F(3)=5,F(5)=3,F(1)=7,F(7)=5$ and absorbing $D$, recovery follows flips from either state of the cycle. Yet, for a uniform initial distribution on $A$, after one flip the probability of being in $A$ itself one step later is $1/2$, although the probability of remaining in $\mathcal V$ is 1. Contrast with respect to the regime $A$ differs from contrast with respect to the indicator $V$.

For a fixed cycle of exact period two, there are eight ways to assign the images of the other two viable states so that both eventually enter the cycle: four direct-entry assignments and two assignments for each of the two possible intermediate states. With no restrictions on the four rows of $D$, this gives $8\cdot8^4=32768$ laws; with absorbing $D$, it gives $8\cdot4^4=2048$. These counts refer to one chosen cycle. The formal equality $F(A)=A$, without interchange of the two states, is insufficient for this count: it also permits two fixed points.

### B.2. A Four-Bit Recovery Automaton

The limitation in the preceding section can be overcome by adding distinguishable viable states. One concrete example uses $(E,M,W,V)$, where $W$ is a binary flag indicating readiness for another error. It is not posited as physical energy or as a model of metabolism.

For $V=0$, set

$$
F_4(E,M,W,0)=(1-E,E,0,0).
$$

For $V=1$, define

$$
F_4(E,M,W,1)=
\begin{cases}
(1-E,E,1,1),&M\ne E,\\
(1-E,E,0,1),&M=E,\ W=1,\\
(1-E,E,0,0),&M=E,\ W=0.
\end{cases}
$$

The two-cycle $A_4=\{(0,1,1,1),(1,0,1,1)\}$ is invariant. From either of its states, a single flip of $M$ yields correct memory alignment and $W=0,V=1$ at the first transition. The next transition without an error restores $W=1$ and returns the system to $A_4$. Thus, recovery of the full state of the regime requires two transitions, including the transition with the intervention.

If memory is flipped again before the next transition, however, the state with $W=0$ enters $V=0$. For an initial state in $A_4$ and an arbitrary sequence of flip indicators $\eta_1,\ldots,\eta_h$, the exact survival criterion is the absence of two adjacent ones:

$$
V_h=1
\quad\Longleftrightarrow\quad
\eta_{n-1}\eta_n=0\ \text{for all }2\le n\le h.
$$

After any transition that preserves viability, memory is aligned again; the flag $W$ equals 0 exactly when the most recent flip required recovery. A step without a flip restores $W=1$. This proves the criterion by induction.

For independent flips with constant probability $\varepsilon$, denote the survival probability by $R_h$. Then

$$
R_0=R_1=1,\qquad
R_h=(1-\varepsilon)R_{h-1}
+\varepsilon(1-\varepsilon)R_{h-2},
\quad h\ge2.
$$

The first summand corresponds to a final step without a flip; the second corresponds to an ending of 01. For example, $R_2=1-\varepsilon^2$. For $0<\varepsilon\le1$ and $h\ge2$,

$$
R_h\le(1-\varepsilon^2)^{\lfloor h/2\rfloor}\longrightarrow0,
$$

because survival requires the absence of the pair 11 in each of the nonoverlapping two-step blocks. The reserve improves resilience to isolated errors but does not ensure indefinite survival under this noise.

This example proves that recovery after a single flip from either phase is compatible with nonzero sensitivity to repeated flips under the criterion $V=1$. The minimality of the change from three to four binary coordinates pertains only to these joint requirements and the fixed type of representation. Superiority over all reactive controllers has not been established for $F_4$; a separate comparison theorem is given in Appendix C. In that problem, the admissible class of recoverable errors is restricted by phase, so the three-bit theorem of this appendix neither replaces nor refutes its formulation.

## Appendix C. Memory as a Computational Resource in a Partially Observed Task

### C.1. Environment, Observations, and Transition Order

The full state of the selected system with memory is

$$
S_t=(G,\varphi_t,M_t,V_t).
$$

Here $G,M_t,V_t\in\{0,1\}$ and $\varphi_t\in\{0,1,2\}$. Denote this state space by $\mathcal S$; it contains $2\cdot3\cdot2\cdot2=24$ states. The hidden bit $G$ is chosen uniformly once and then remains constant. The phase belongs to the environment and advances cyclically. Initially, $\varphi_0=0$, $V_0=1$, and $M_0$ is any value fixed in advance, without reference to the hidden $G$.

The controller receives only a bit or a symbol indicating the absence of information:

$$
O_t=\begin{cases}
G,&\varphi_t=0,\\
\bot,&\varphi_t\ne0.
\end{cases}
$$

The phase is not part of the observation. The controller with memory requires neither a clock nor a counter: the visible bit itself triggers the register update.

At the start of a step, a memory bit flip $D_t\in\{0,1\}$ may occur. It is applied before the action is selected and before the register is updated. Denote the corrupted value by

$$
\widehat M_t=M_t\oplus D_t.
$$

The selected policy $\pi^*$ outputs the action $a_t=\widehat M_t$. After the action is selected, the register is updated according to the current observation:

$$
M_{t+1}=\begin{cases}
O_t,&O_t\in\{0,1\},\\
\widehat M_t,&O_t=\bot.
\end{cases}
$$

Thus, when a bit is available, its value is written to the register; when no bit is available, the current, possibly corrupted, memory content is retained. On the same transition, the environment updates the other coordinates:

$$
G_{t+1}=G_t=G,\qquad
\varphi_{t+1}=(\varphi_t+1)\bmod3,
$$

$$
V_{t+1}=V_t\,\mathbf{1}_{\{\varphi_t\ne1\ \text{or}\ a_t=G\}}.
$$

Tests occur at steps $t=1,4,7,\ldots$. An incorrect action at such a step sends the system into the absorbing sector $V=0$. At other steps, the action does not affect $V$. Nor does it change $G$ or the phase, and the environment does not record it for subsequent retrieval. Actions therefore cannot serve as a hidden external register. Past observations or actions are not supplied to the controller through any other channel.

With $D_t=0$, these rules define a closed finite automaton with 24 states. For nonzero $D_t$, the same automaton is considered with explicitly specified interventions. The number 24 refers to the selected deterministic controller and its environment; it is not the state count of an arbitrary augmented randomized competitor.

### C.2. Reactive Policies and Finite Controllers

Reactive policies are defined by

$$
a_t=f_t(O_t,U).
$$

The functions $f_t$ are chosen in advance. The variable $U$ denotes the policy's entire private random source, independent of $G$. A single shared random source for the entire trajectory is permitted, as are arbitrary dependencies among its components. Even explicit dependence of the policy on the step number is permitted. Deterministic and stationary policies are included in this class.

Information about past observations cannot be retained in $U$ or any other medium: the random source is not updated using the observed $G$. This functional definition of the class is stronger than the informal statement that “the action distribution depends only on the current observation,” which could be misconstrued as a condition on marginal distributions alone.

The environment, observations, action set $\{0,1\}$, initial distribution, success criterion, and horizon are identical for all policies. Access to the step number is permitted throughout the comparison; the selected policy with memory does not use it. The resource distinction under study is the availability of one retained bit. The energy costs of reading, writing, and storage are not specified here. The result therefore does not assert equality of all physical costs or establish a “zero cost” of memory.

**The general class of finite controllers.** To state memory minimality precisely, let $\mathcal C_k$ denote the class of controllers with a memory set $\mathcal M$ of cardinality $k\ge1$. In the absence of corruption,

$$
a_t=\alpha_t(M_t,O_t,U),\qquad
M_{t+1}=\mu_t(M_t,O_t,U),\qquad
M_0=m_0(U).
$$

The rules use only the current memory, the current observation, the step number, and the prespecified source $U$, independent of $G$. Neither the history of actions and observations, nor its recording in $U$, nor observation of $V$ is permitted. When $k=1$, there is only one internal state, so $\mathcal C_1=\mathcal R$. The selected policy $\pi^*$ belongs to $\mathcal C_2$. A memory with $k$ distinguishable states has information capacity $\log_2 k$; if the storage medium consists of separate binary cells, then to encode arbitrary $k$ states, $\lceil\log_2 k\rceil$ such cells are necessary and sufficient. The relevant case here is $k=2$, namely one bit.

### C.3. The Exact Advantage of One Bit of Memory

Suppose there is no corruption: $D_t=0$ for all $t$. For every integer $N\ge1$,

$$
\sup_{\rho\in\mathcal R}\mathbb P_\rho(V_{3N}=1)=\frac12,
$$

$$
\mathbb P_{\pi^*}(V_{3N}=1)=1.
$$

Because $V=0$ is absorbing, the event $V_{3N}=1$ is equivalent to maintaining $V=1$ throughout the horizon under consideration.

**Proof for the reactive class.** At every test, the observation is $\bot$. Denote the reactive actions at the tests by

$$
A_j=f_{3j+1}(\bot,U),\qquad 0\le j<N.
$$

The entire vector $(A_0,\ldots,A_{N-1})$ is independent of $G$. Mutual independence of the $A_j$ themselves is not required. Survival is possible only when all these actions coincide with the same hidden bit. Write

$$
r_b=\mathbb P(A_0=\cdots=A_{N-1}=b),\qquad b\in\{0,1\}.
$$

Then

$$
\mathbb P_\rho(V_{3N}=1)=\frac{r_0+r_1}{2}\le\frac12.
$$

The events defining $r_0$ and $r_1$ are disjoint, so $r_0+r_1\le1$. The constant action 0 or the constant action 1 attains the bound $1/2$.

**Proof for the policy with memory.** At step $t=0$, $G$ is available, so regardless of the initial value $M_0$ chosen in advance, the update sets $M_1=G$. In the absence of corruption, every subsequent update either retains this bit or writes the same value $G$. Hence $M_t=G$ for all $t\ge1$. Every test succeeds, and $V_t=1$ at every step.

**Infinite horizon.** Let $E_\infty=\{V_t=1\text{ for all }t\ge0\}$. For any reactive policy, $E_\infty$ is contained in the event of passing the first test, so its probability is at most $1/2$. A constant policy survives indefinitely exactly when its action matches $G$, attaining probability $1/2$. Policy $\pi^*$ survives on each of the two possible trajectories determined by $G$ and has probability 1. Thus,

$$
\sup_{\rho\in\mathcal R}\mathbb P_\rho(E_\infty)=\frac12,
\qquad
\mathbb P_{\pi^*}(E_\infty)=1.
$$

This is a statement about the infinite mathematical continuation of the specified automaton. The physical resources required for unbounded operation are not included in the model.

**Memory minimality.** A controller with a single internal state retains no information about the past observation and belongs to the reactive class. It cannot attain success probability 1 when both values of $G$ have positive mass. A controller with two distinguishable memory states attains this probability using the stated policy. Thus, within this class of finite controllers, the minimum retained memory required for the ideal result consists of two states, or one bit.

### C.4. The Initial Distribution and a Shared Random Source

If the uniform distribution is replaced by $\mathbb P(G=1)=\pi$, then for every $N\ge1$ the exact reactive optimum is

$$
\sup_{\rho\in\mathcal R}\mathbb P_\rho(V_{3N}=1)=\max(\pi,1-\pi).
$$

The proof repeats the preceding calculation with weights $1-\pi$ and $\pi$; the bound is attained by the constant action corresponding to the more likely bit. The policy with memory still achieves 1, so the gap is $\min(\pi,1-\pi)$. It is positive for $0<\pi<1$. If the hidden bit is known in advance with probability 1, separate memory is unnecessary for this task. The same comparison holds on the infinite horizon without corruption.

For uniform $G$, fresh independent random actions yield a separate special case. If, at each test, a reactive policy independently chooses 1 with probability $\theta$, then

$$
\mathbb P(V_{3N}=1)=\frac{\theta^N+(1-\theta)^N}{2}.
$$

For $0<\theta<1$, this probability tends to zero. However, a single shared independent fair random bit, selected once and used as a constant action, yields $1/2$ for every $N$. The marginal action distributions may be identical while the survival probabilities differ. Thus, the formula for fresh independent actions does not extend to a shared random source; the general upper bound $1/2$ does.

### C.5. The Exact Recovery Basin

Now consider any of the 24 states of the selected automaton in the absence of further corruption. The maintained regime

$$
\mathcal K=\{(G,\varphi,M,V):V=1,\ M=G\}
$$

contains six states and is invariant. The exact recovery basin for this regime while preserving $V=1$ is

$$
\mathcal B=\{(G,\varphi,M,V)\in\mathcal S:
V=1,\ (\varphi\ne1\ \text{or}\ M=G)\}.
$$

It contains ten states. From every state in $\mathcal B$, the system enters $\mathcal K$ in at most two transitions.

**Proof.** The six states in $\mathcal K$ are already in the regime and remain there. Incorrect memory at $\varphi=0$ is overwritten in one transition. Incorrect memory at $\varphi=2$ is first retained until the next phase 0 and is then overwritten; two transitions are required. These two cases contribute another four states, since $G$ has two possible values. In the two remaining states with $V=1$, incorrect memory, and $\varphi=1$, the next test immediately sends the system to $V=0$. All twelve states with $V=0$ remain outside $\mathcal K$ forever. This accounts for all 24 states and establishes the exactness of the recovery basin.

For example, suppose an error is applied immediately before the action at time $t=2$, when the previously correct memory is in phase 2. After the transition $2\to3$, it remains incorrect. At step $t=3$, $G$ becomes available again, and the transition $3\to4$ sets $M_4=G$. The test at $t=4$ succeeds. The correct recovery time is **two transitions after the error, including one transition that reads the bit again**, with recovery completed before the next test.

An error before the action in phase 0 is removed in one transition. An error before the action in phase 1 causes failure on that transition. Subsequent memory correction does not restore $V$, because the nonviable sector is absorbing. These distinctions specify a concrete boundary of recovery.

### C.6. Repeated Corruption

With the specified initial state, the following pathwise identity holds for every sequence of binary interventions $D_t$:

$$
V_{3N}=\prod_{j=0}^{N-1}\mathbf{1}_{\{D_{3j+1}=0\}}.
$$

**Proof.** Every step in phase 0 sets the memory to the correct value, regardless of its previous state and the error before the update at that step. Thus, immediately before the error at the next test, $M=G$. The test succeeds exactly when no bit flip occurs at that test. Phase 2 errors occur after a test and are removed by the next phase 0 update before the following test. Induction over cycles yields the product.

Consequently, any repeated errors in phases 0 and 2 are harmless to $V$, including dependent and adversarially chosen errors. The regime of correct memory may be disrupted temporarily, but it is restored before the next test. This statement concerns bit flips of the specified register before the action and update. The source $G$, observation recognition, the update rule, and the other coordinates are not corrupted.

If the errors at the tests are jointly independent and

$$
\mathbb P(D_{3j+1}=1)=\varepsilon_j,
$$

then

$$
\mathbb P(V_{3N}=1)=\prod_{j=0}^{N-1}(1-\varepsilon_j).
$$

Independence is required for this probabilistic factorization, but not for the pathwise identity. With a constant critical error probability $\varepsilon$, the result is $(1-\varepsilon)^N$. For every fixed $\varepsilon>0$, independent errors imply that infinite survival has probability zero. If each critical error has probability zero, errors in the other phases may be arbitrary, and survival occurs with probability 1. If $D_{3j+1}=0$ on every trajectory for all $j$, survival occurs on every trajectory. The existence of safe phases does not imply robustness to arbitrary corruption.

### C.7. An Arbitrary Horizon and the Viability Set

With the standard initial state, the number of tests whose results are already reflected in state $S_T$ is

$$
n(T)=\left\lfloor\frac{T+1}{3}\right\rfloor,\qquad T\in\mathbb N_0.
$$

The formula includes $n(0)=n(1)=0$. Hence, for the selected policy $\pi^*$ and any error schedule,

$$
V_T=\prod_{j=0}^{n(T)-1}\mathbf 1_{\{D_{3j+1}=0\}},
$$

where the empty product equals 1. The test at time $t=3j+1$ affects $V$ starting from state $S_{3j+2}$; this explains the index shift. In particular, $V_{3N-1}=V_{3N}=V_{3N+1}$ for $N\ge1$. In the absence of corruption,

$$
\sup_{\rho\in\mathcal R}\mathbb P_\rho(V_T=1)=\max(\pi,1-\pi),
\qquad
\mathbb P_{\pi^*}(V_T=1)=1,\qquad T\ge2.
$$

For $T=0,1$, the survival probability is 1 for every controller: no tests have occurred yet. The proof for $T\ge2$ is the proof of C.3 applied to $n(T)$ tests.

For the error-free transition $F$, the exact recovery basin can also be written as

$$
\mathcal B
=\{S\in\mathcal S:V(F(S))=1\}
=\{S\in\mathcal S:\forall t\ge0,\ V(F^t(S))=1\}
=\{S\in\mathcal S:F^2(S)\in\mathcal K\}.
$$

Indeed, one-step survival is equivalent to $V=1$ and $(\varphi\ne1\text{ or }M=G)$; these are exactly the ten states in $\mathcal B$. Each enters $\mathcal K$ within two transitions, after which $\mathcal K$ is invariant. If $F^2(S)\in\mathcal K$, the absorbing nature of $V=0$ rules out loss of viability at earlier steps. Here, $F^{-2}(\mathcal K)$ would denote the preimage under $F^2$, not the existence of an invertible operator $F$.

### C.8. The Optimum for One-Bit Controllers under Fresh Noise

The result in this subsection requires a stronger noise assumption than the formula for the fixed policy $\pi^*$ in C.6. This distinction is essential: mutual independence of critical errors does not prevent another phase from informing the controller about a future error.

Consider the class $\mathcal C_2$ with one retained bit and the same observations and information-access rules as in C.2. The rules may depend on $t$ and on a private source $U$ selected in advance and independent of $G$:

$$
a_t=\alpha_t(\widehat M_t,O_t,U),\qquad
M_{t+1}=\mu_t(\widehat M_t,O_t,U),\qquad
\widehat M_t=M_t\oplus D_t.
$$

Initially, $M_0=m_0(U)$; past observations and actions are accessible only through this bit. The controller does not observe $V$ or record its history in $U$.

**Freshness assumption.** For every $j$, suppose that

$$
\mathcal H_j=\sigma(G,U,D_0,\ldots,D_{3j}),
\qquad
\mathbb P(D_{3j+1}=1\mid\mathcal H_j)=\varepsilon_j
\quad\text{almost surely},
$$

where $\varepsilon_j\in[0,1]$ is a prespecified number. For any selected controller, its memory before the test and the outcomes of previous tests are determined by this history. The condition means that information from the past does not change the probability of the next critical error. A simple sufficient case is that all errors are jointly independent and independent of $(G,U)$. More general dependent errors in safe phases are permitted, provided the stated freshness condition holds.

**Theorem.** Under these conditions, with $\mathbb P(G=1)=\pi$ and $N\ge1$,

$$
\sup_{\gamma\in\mathcal C_2}\mathbb P_\gamma(V_{3N}=1)
=\max\left\{m,\ Q_N\right\},
\qquad
m=\max(\pi,1-\pi),\quad
Q_N=\prod_{j=0}^{N-1}\max(1-\varepsilon_j,\varepsilon_j).
$$

**Proof of the upper bound.** At test $j$, the observation is $\bot$, so for a given $U$ the action as a function of the corrupted bit is one of the four maps $\{0,1\}\to\{0,1\}$. Let $C\in\sigma(U)$ be the event that at least one of these functions is constant. The index of the first such test and the constant action value $b(U)$ are determined solely by $U$. Survival along the entire trajectory on $C$ requires $G=b(U)$. Independence of $G$ and $U$ therefore gives

$$
\mathbb P(\{V_{3N}=1\}\cap C)
\le \mathbb P(\{G=b(U)\}\cap C)
\le m\,\mathbb P(C).
$$

On the complement $C^c$, all action functions at the tests are bijections: either the identity or a bit flip. Given the history, the hidden bit, and an already successful prefix, there is exactly one value of the current error for which the action matches $G$. By freshness, the conditional probability of that value is at most $\max(1-\varepsilon_j,\varepsilon_j)$. The event $C^c$ and success at previous tests are measurable with respect to $\mathcal H_j$, so successive conditional bounds yield

$$
\mathbb P(\{V_{3N}=1\}\cap C^c)\le Q_N\,\mathbb P(C^c).
$$

Adding gives $m\mathbb P(C)+Q_N\mathbb P(C^c)\le\max(m,Q_N)$. The proof does not require conditioning on a single point of the random source $U$ and applies to any specified measurable space for that source.

**Attainability.** The constant action corresponding to the more likely value of $G$ achieves $m$ and ignores the corruptible register. Another controller writes $G$ at every reading and, at the test, uses $\widehat M$ when $\varepsilon_j\le1/2$ or $1\oplus\widehat M$ when $\varepsilon_j>1/2$. Each test succeeds with probability $\max(1-\varepsilon_j,\varepsilon_j)$; freshness yields the product $Q_N$. Before every test, reading resets $M=G$, so safe-phase errors do not impair this attaining policy. This proves the theorem.

**Why the weaker assumption is insufficient.** Independence of critical errors from one another and from $(G,U)$ is insufficient if arbitrary dependencies involving errors in other phases are permitted. The following counterexample demonstrates the need for an additional restriction. Even for a single test, take independent fair bits $G,Z$, initial memory $M_0=0$, and errors $D_0=D_1=Z$. In the reading phase, the controller receives $O_0=G$ and corrupted memory $\widehat M_0=Z$. It writes

$$
M_1=O_0\oplus\widehat M_0=G\oplus Z.
$$

At the test, it chooses $a_1=\widehat M_1$. Then

$$
a_1=M_1\oplus D_1=(G\oplus Z)\oplus Z=G.
$$

The success probability is 1, although the formula without freshness would give $\max(1/2,1/2)=1/2$. Exactly one retained bit is used; the future error is not communicated directly, but its value is revealed by the correlated error at the preceding step. The counterexample does not affect C.6: the fixed policy $\pi^*$ still has success probability $1/2$ in this example because it simply writes $G$ and does not compensate for the known noise.

**The advantage horizon for a specific policy.** With a constant $0<\varepsilon\le1/2$, the fixed policy $\pi^*$ has success probability $(1-\varepsilon)^N$, whereas the reactive optimum is $m$. Its strict advantage therefore exists exactly when

$$
1\le N<\frac{\ln m}{\ln(1-\varepsilon)}.
$$

Equality may occur at the boundary; $N$ must be an integer. Under fresh noise, $\pi^*$ is optimal in $\mathcal C_2$ if and only if $(1-\varepsilon)^N\ge m$. The class $\mathcal C_2$ itself never performs worse than the reactive class: it contains constant policies that ignore the register. Thus, a specific noisy policy may deteriorate as the horizon increases, whereas the optimum cannot deteriorate merely because memory use is permitted. When $\varepsilon=0$, the logarithmic expression is not used; the error-free result is already given in C.3. When $\varepsilon=1/2$ and $m=1/2$, equality holds only at $N=1$; there is no strict advantage.

### C.9. The Infinite Horizon and Conditional Hazards

For the fixed policy $\pi^*$ and jointly independent critical errors, continuity from above of countably additive probability gives

$$
\mathbb P_{\pi^*}(E_\infty)
=\prod_{j=0}^\infty(1-\varepsilon_j).
$$

This number is positive if and only if

$$
\varepsilon_j<1\ \text{for all }j,
\qquad
\sum_{j=0}^\infty\varepsilon_j<\infty.
$$

**Proof.** A factor with $\varepsilon_j=1$ immediately makes the product zero. Otherwise, positivity of the product is equivalent to convergence of the series $-\ln(1-\varepsilon_j)$. The inequality $-\ln(1-x)\ge x$ makes convergence of $\sum\varepsilon_j$ necessary. If this series converges, then $\varepsilon_j\to0$, and eventually $\varepsilon_j\le1/2$; on this tail, $-\ln(1-x)\le2x$. A finite number of initial positive factors does not change positivity of the limit, so the condition is sufficient.

This is an application of the standard criterion for infinite products. Having finitely many errors is not equivalent to having no errors at all. In the model considered here, the first critical error already sets $V$ irreversibly to zero, so the quantity being calculated is precisely the probability of having no critical errors.

Two exact examples are useful. For $\varepsilon_j=1/(j+2)$, the probability after $N$ tests is $1/(N+1)$ and tends to zero. For $\varepsilon_j=1/(j+2)^2$, the telescoping product is

$$
\prod_{j=0}^{N-1}\left(1-\frac{1}{(j+2)^2}\right)
=\frac{N+2}{2(N+1)}
\longrightarrow\frac12.
$$

Both noise sequences decrease to zero; their effects on infinite survival differ. The positive limit in the second example remains a probability of operation of the specified policy in the specified model.

**Extension without the independence assumption.** Denote the event of no errors at the first $j$ critical steps by

$$
A_0=\Omega,\qquad
A_j=\bigcap_{i=0}^{j-1}\{D_{3i+1}=0\}.
$$

As long as $\mathbb P(A_j)>0$, define the conditional hazard

$$
h_j=\mathbb P(D_{3j+1}=1\mid A_j).
$$

By the definition of conditional probability,

$$
\mathbb P(A_{j+1})=\mathbb P(A_j)(1-h_j),
\qquad
\mathbb P_{\pi^*}(V_{3N}=1)=\prod_{j=0}^{N-1}(1-h_j).
$$

The product formula applies for those $N$ for which all constituent $h_j$ are defined; it includes the first prefix of probability zero, if one occurs. Independence is not required here. Once a finite prefix has probability zero, all subsequent survival probabilities are zero, and subsequent conditional hazards are undefined. If every finite prefix has positive probability, then

$$
\mathbb P_{\pi^*}(E_\infty)>0
\quad\Longleftrightarrow\quad
\sum_{j=0}^\infty h_j<\infty.
$$

The proof uses the same infinite product and continuity of the measure. This applies the standard chain rule to the survival event of this automaton.

For example, if $D_{3j+1}=Z$ for all $j$, where $\mathbb P(Z=1)=\varepsilon\in(0,1)$, all marginal error probabilities equal $\varepsilon$, but

$$
h_0=\varepsilon,\quad h_j=0\ (j\ge1),
\qquad
\mathbb P_{\pi^*}(E_\infty)=1-\varepsilon.
$$

Extending the criterion based on the sum of marginal $\varepsilon_j$ to dependent noise would incorrectly give zero. Conditional hazards correct this without changing the automaton's dynamics.

### C.10. Errors before the Action and after Writing

Changing the timing of an intervention requires explicitly changing the transition. Suppose a step permits two error bits: $D_t^{\rm pre}$ before the action and writing, and $D_t^{\rm post}$ after the new register value has been formed:

$$
\widehat M_t=M_t\oplus D_t^{\rm pre},\qquad a_t=\widehat M_t,
$$

$$
M_{t+1}
=
\begin{cases}
O_t,& O_t\in\{0,1\},\\
\widehat M_t,& O_t=\bot
\end{cases}
\ \oplus D_t^{\rm post}.
$$

The other coordinates and the order in which the action is checked remain unchanged. After reading, $M_{3j+1}=G\oplus D_{3j}^{\rm post}$, so the action at the test is $G\oplus D_{3j}^{\rm post}\oplus D_{3j+1}^{\rm pre}$. Hence, pathwise,

$$
V_{3N}
=\prod_{j=0}^{N-1}
\mathbf 1_{\{D_{3j}^{\rm post}\oplus D_{3j+1}^{\rm pre}=0\}}.
$$

When both types of noise are allowed simultaneously, there are two potentially harmful interventions per cycle: an error after writing in phase 0 and an error before the action in phase 1. Two bit flips at these positions cancel one another; a single bit flip causes failure. The phrase “one hazardous window per cycle” is correct separately for purely pre-action or purely post-write noise, but not as a literal count of all intervention positions in the mixed model.

If the two bits in a pair are independent, with probabilities $\alpha_j=\mathbb P(D_{3j}^{\rm post}=1)$ and $\beta_j=\mathbb P(D_{3j+1}^{\rm pre}=1)$, the probability of an uncancelled error is

$$
q_j=\alpha_j(1-\beta_j)+(1-\alpha_j)\beta_j
=\alpha_j+\beta_j-2\alpha_j\beta_j.
$$

If, in addition, these pairs are jointly independent across cycles, the survival probability is $\prod_{j=0}^{N-1}(1-q_j)$. With dependence within a pair, one should use $q_j=\mathbb P(D_{3j}^{\rm post}\ne D_{3j+1}^{\rm pre})$; with dependence across cycles, one should use the joint probability of no effective errors or the conditional hazards of C.9.

Recovery in this task relies on repeatedly reading the unchanged hidden bit. It presupposes the reliability of the source, observations, and update rules. A mechanism of self-assembly, the resource cost of memory, and a physical implementation are outside the formulation.


## Appendix D. Observed Trajectories and Symmetries of Families

Let the group of admissible relabelings $G$ act on laws by conjugation $F\mapsto gFg^{-1}$. Each individual relabeling is a bijection of the entire space $\mathcal C_3$ and therefore preserves the family cardinality 4096 and its fraction $1/4096$ under the uniform measure.

A different object is the saturation of the family,

$$
G\cdot\mathcal S_*=\bigcup_{g\in G}g\mathcal S_*g^{-1}.
$$

It includes a law if there exists at least one admissible relabeling under which the law satisfies the four requirements. This broadens the selection criterion. Its cardinality is not the number of isomorphism classes.

| Admissible relabelings | Group order | Number of labeled laws in the saturation | Fraction of $8^8$ |
| --- | --- | --- | --- |
| Polarity flips of the three bits | $8$ | $16384$ | $1/1024$ |
| Flips and permutations of the three coordinates | $48$ | $49152$ | $3/1024$ |
| All permutations of the eight states | $40320$ | $965328$ | $60333/1048576$ |

When coordinates or states are permuted, the physical roles of the indicator $V$, the register $M$, and the admissible intervention must be carried over together with their definitions. Otherwise, the task itself is being changed. In particular, an arbitrary permutation of the eight states need not preserve the operation “change only one memory bit.”


### D.1. All Infinite Sequences of the Selected Family

Consider the sequences of full labeled states, including the initial state, generated by all $4096\cdot8=32768$ pairs $(F,S_0)\in\mathcal S_*\times\mathcal X$. Sequences related by time shifts or state permutations are not identified.

Only one sequence is possible from each of the two states in $A$. From a fixed state in $D$, where the dynamics remains within a four-element set, the sequence is determined by the chain of distinct states before the first repetition and the position to which it returns. Counting by the number of transitions before the first repetition gives

$$
1+3\cdot2+3\cdot2\cdot3+3\cdot2\cdot1\cdot4=49.
$$

These terms correspond respectively to one self-transition; three choices of the next state and two closing positions; six chains of three distinct states and three closing positions; and six chains of four states and four closing positions.

From a fixed state in $B$, the first transition chooses one of four states in $D$, followed by one of the 49 sequences. This gives $4\cdot49=196$ possibilities. In total,

$$
2\cdot1+4\cdot49+2\cdot196=590.
$$

The prefix through $S_5$, inclusive, already distinguishes all possibilities: after the transition out of $B$, the first repetition within $D$ occurs no later than the fourth additional transition. After a repetition, determinism uniquely specifies the infinite continuation.

The number 590 has no probabilistic meaning on its own. Different sequences have different numbers of generating pairs; a uniform measure on pairs does not automatically induce a uniform measure on the 590 sequences.

### D.2. Bit Flips and Automorphisms of the Cube

For the group of flips of the three bits, the family stabilizer has order 2: the identity and the simultaneous flip of $E,M$. There are $8/2=4$ distinct transformed families.

For the group of 48 transformations that also permits coordinate permutations, the family stabilizer has order 4: one may swap $E,M$, flip them simultaneously, or combine these operations while preserving $V$. There are $48/4=12$ families.

These families are pairwise disjoint. Each has a distinguished isolated two-cycle $A$ along a diagonal of one cube face and an opposite absorbing face $D$. If two distinguished cycles share a vertex, deterministic exchange forces them to coincide; a diagonal pair uniquely determines its face, so the families coincide as well. If the cycles are distinct, each must lie in the absorbing face of the other family. Uniqueness of the face containing such a diagonal pair makes the two absorbing faces opposite. The two remaining states of the nonabsorbing face of the first family would then have to map simultaneously into both disjoint absorbing faces, a contradiction.

The saturation cardinalities are therefore

$$
4\cdot4096=16384,\qquad
12\cdot4096=49152.
$$

### D.3. All Permutations of the Eight States

Under arbitrary relabeling, the states of a law remain eight distinguishable labels; the result below again counts labeled tables.

A law belongs to the saturation under $S_8$ if and only if there is a pair $A=\{u,v\}$ with the following properties:

1. $F(u)=v,F(v)=u$.
2. $F^{-1}(A)=A$: no other state enters this two-cycle.
3. The image of the remaining six states has cardinality at most four.

Necessity follows from the definition of $\mathcal S_*$. For sufficiency, choose a four-element set $D$ within the complement of $A$ that contains the entire image of that complement. Then $F(D)\subseteq D$, and the two remaining states in $B$ also map into $D$. A relabeling yields exactly the original structure.

For a fixed pair $A$, the number of maps from the six-element complement to itself whose image has cardinality at most 4 is

$$
6^6-6!-\binom65\,5!\,15=35136.
$$

We subtract bijections, with six image points, and maps with exactly five image points; there are 15 partitions of the six inputs into five nonempty groups.

The total number of pairs $A$ is $\binom82=28$. Two distinct distinguished cycles of the same law must be disjoint. The number of unordered pairs of such cycles is

$$
\frac12\binom82\binom62=210.
$$

On the remaining four states, the image must have cardinality at most 2. The number of such maps is

$$
4+\binom42(2^4-2)=88.
$$

Three distinguished cycles cannot occur simultaneously: in the complement of any one of them, the other two already contribute four image points, and the two remaining states must have at least one image point outside all the isolated cycles. This violates the bound of 4. By inclusion–exclusion,

$$
|S_8\cdot\mathcal S_*|
=28\cdot35136-210\cdot88
=965328.
$$

The stabilizer of the family itself has order $2!\,2!\,4!=96$. Indeed, $A$ is characterized as the two unique rows whose outputs are fixed throughout the family; $D$ is characterized as the set of possible outputs of each remaining row. The stabilizer must therefore preserve $A,D$ and the remaining $B$. Conversely, arbitrary permutations within $A,B,D$ preserve the family. Hence there are $40320/96=420$ distinct transformed subfamilies. They intersect, and neither 420 nor 965328 is the number of isomorphism classes of individual laws.

## Appendix E. Finite Additivity and Limit Events

This section considers positive normalized finitely additive functions on explicitly specified event algebras. These examples clarify the role of countable additivity in standard limiting conclusions.

### E.1. What Follows from Monotonicity and What Requires Continuity

Write $U_N=\bigcup_{n=1}^{N}A_n$ and suppose that $U=\bigcup_{n\ge1}A_n$ belongs to the event algebra under consideration. Positive finite additivity implies monotonicity, so

$$
\mu(U)\ge\mu(U_N)=P_N.
$$

If $P_N\to1$, this already implies $\mu(U)=1$. Thus, the limiting conclusion about at least one success remains valid under finite additivity alone when the infinite union is measurable and the finite probabilities are $P_N=1-(1-p)^N$ with $0<p<1$.

If $P_N\to L<1$, monotonicity alone gives only $\mu(U)\ge L$. Concluding that $\mu(U)=L$ requires continuity from below for this sequence. In the usual probability model, it follows from countable additivity:

$$
\mathbb P(U)=\lim_{N\to\infty}\mathbb P(U_N).
$$

Let $B_0=\Omega$, $B_n=\bigcap_{k=1}^n A_k^c$, and let $q_n=\mu(A_n\mid B_{n-1})$ be defined when $\mu(B_{n-1})>0$. The finite chain rule gives $\mu(B_N)=\prod_{n=1}^N(1-q_n)$. When all $q_n<1$, convergence of $\sum_nq_n$ implies a positive limit of this product. Identifying that limit with the mass of an infinite sequence of failures requires continuity from above. Under countable additivity, the standard criterion is

$$
\mathbb P\left(\bigcup_{n\ge1}A_n\right)=1
\quad\Longleftrightarrow\quad
\sum_{n\ge1}q_n=\infty.
$$

The case $q_n=1$ at a finite step is treated separately: by that step, the probability of at least one success is already 1. Basic continuity and measure-extension properties are presented, for example, by Durrett.[^app_durrett]

### E.2. Identical Finite Distributions and Different Masses of an Infinite Event

Let

$$
\Omega=\{0,1\}^{\mathbb N},\qquad 0<p<1.
$$

For a finite set of coordinates $J\subset\mathbb N$ and a map $\sigma:J\to\{0,1\}$, define the cylinder

$$
C_\sigma=\{\omega:\omega_j=\sigma(j)\text{ for }j\in J\}.
$$

The algebra $\mathcal A$ consists of finite unions of such cylinders. Assign the probabilities of independent bits to the basic cylinders:

$$
P_0(C_\sigma)=p^{n_1}(1-p)^{n_0},
$$

where $n_1$ and $n_0$ are the numbers of ones and zeros in $\sigma$. For an arbitrary element of $\mathcal A$, take a finite partition over all coordinates involved and sum the masses of the corresponding atoms. The definition is independent of the partition: adding one free coordinate replaces a weight $w$ by the sum $wp+w(1-p)=w$. Thus, $P_0$ is positive, normalized, and finitely additive.

This function has the usual countably additive extension. To verify the extension hypothesis, note that elements of $\mathcal A$ are both open and closed in the compact space of binary sequences equipped with the topology of coordinatewise convergence. Compactness can be obtained by a diagonal choice of a subsequence converging in every coordinate. If $C_n\in\mathcal A$ decrease and have empty intersection, then some $C_n$ is already empty: otherwise, the nested nonempty closed sets would have a common point. Hence $P_0$ is continuous at the empty set.

Now, if pairwise disjoint $B_n\in\mathcal A$ have a union $B\in\mathcal A$, the remainders $B\setminus\bigcup_{n\le N}B_n$ decrease to the empty set. Finite additivity and the stated continuity give $P_0(B)=\sum_nP_0(B_n)$. Thus, $P_0$ is a premeasure and, by the Carathéodory theorem, extends uniquely to a probability $P$ on $\sigma(\mathcal A)$.[^app_durrett]

Denote the set of sequences containing finitely many ones by

$$
E_{\mathrm{fin}}=\left\{\omega:\sum_{n\ge1}\omega_n<\infty\right\}.
$$

It belongs to $\sigma(\mathcal A)$ because

$$
E_{\mathrm{fin}}=\bigcup_{N\ge0}T_N,
\qquad
T_N=\bigcap_{n>N}\{\omega_n=0\}.
$$

For every positive integer $M$, we have $P(T_N)\le(1-p)^M$, hence $P(T_N)=0$. Countable subadditivity gives

$$
P(E_{\mathrm{fin}})=0,\qquad P(E_{\mathrm{fin}}^c)=1.
$$

We now construct a different, merely finitely additive probability. Every nonempty cylinder intersects both $E_{\mathrm{fin}}$ and $E_{\mathrm{fin}}^c$: a finite restriction can be completed either with an all-zero tail or with a tail containing infinitely many ones. The same holds for every nonempty element of $\mathcal A$.

Consider the algebra

$$
\mathcal B=
\{(C_1\cap E_{\mathrm{fin}})\cup(C_2\cap E_{\mathrm{fin}}^c):
C_1,C_2\in\mathcal A\}
$$

and define

$$
\mu_{\mathrm{fa}}((C_1\cap E_{\mathrm{fin}})\cup(C_2\cap E_{\mathrm{fin}}^c))=P_0(C_1).
$$

**Well-definedness.** If $C\cap E_{\mathrm{fin}}=C'\cap E_{\mathrm{fin}}$, then the symmetric difference $C\triangle C'$ does not intersect $E_{\mathrm{fin}}$. But every nonempty element of $\mathcal A$ intersects it. Hence $C=C'$. The same argument applies to $E_{\mathrm{fin}}^c$. Thus, the representation of an element of $\mathcal B$ by a pair $(C_1,C_2)$ is unique.

Complements and finite unions of elements of $\mathcal B$ correspond to componentwise operations on pairs. If two elements of $\mathcal B$ are disjoint, their first components are also disjoint: a nonempty intersection of the first components would contain a point of $E_{\mathrm{fin}}$. Finite additivity of $P_0$ therefore implies finite additivity of $\mu_{\mathrm{fa}}$. Positivity and normalization follow directly from the definition.

For $C\in\mathcal A$, its representation has two identical components $C$, so

$$
\mu_{\mathrm{fa}}(C)=P_0(C).
$$

However, the representations of $E_{\mathrm{fin}}$ and $E_{\mathrm{fin}}^c$ give

$$
\mu_{\mathrm{fa}}(E_{\mathrm{fin}})=1,\qquad
\mu_{\mathrm{fa}}(E_{\mathrm{fin}}^c)=0.
$$

All finite coordinate distributions agree with those of independent Bernoulli$(p)$ variables, while the event of infinitely many ones receives the opposite mass. This is not a restriction of the usual measure $P$ to a set of full probability. On the contrary, $E_{\mathrm{fin}}$ has ordinary Bernoulli measure zero.

### E.3. Why This Extension Fails Continuity

The set $E_{\mathrm{fin}}$ is countable: each sequence is determined by a finite set of positions of ones. Enumerate it as $f_1,f_2,\ldots$. For each $f_j$, choose a cylinder $C_j$ containing it, specified by a sufficiently long prefix that

$$
P_0(C_j)\le2^{-(j+1)}.
$$

Such a choice is possible: if $a=\max(p,1-p)<1$, the mass of a cylinder of length $m$ is at most $a^m$, and $a^m\to0$.

Set

$$
D_n=E_{\mathrm{fin}}\setminus\bigcup_{j=1}^{n}C_j.
$$

Each $D_n$ belongs to $\mathcal B$. These sets decrease, and their intersection is empty because each $f_j$ is excluded no later than step $j$. Nevertheless, finite subadditivity of $P_0$ gives

$$
\mu_{\mathrm{fa}}(D_n)
=P_0\left(\Omega\setminus\bigcup_{j=1}^{n}C_j\right)
\ge1-\sum_{j=1}^{n}2^{-(j+1)}
>\frac12.
$$

Hence $\mu_{\mathrm{fa}}(D_n)$ does not tend to $\mu_{\mathrm{fa}}(\varnothing)=0$: continuity from above already fails on the algebra $\mathcal B$ itself.

Nor does $\mu_{\mathrm{fa}}$ have a countably additive extension. Any such extension would have to agree with $P$ on $\sigma(\mathcal A)$ by uniqueness of the extension of the finite distributions. It would therefore have to assign mass zero to $E_{\mathrm{fin}}$, whereas $\mu_{\mathrm{fa}}$ already assigns it mass one.

This example illustrates the boundary of the conclusion about **infinitely many successes**. For coordinate events, the finite probabilities of at least one success still equal $1-(1-p)^N$ and tend to one. Their infinite union cannot automatically be treated as an element of an arbitrary algebra; if it is included in a further finitely additive extension, monotonicity forces its mass to be one. Thus, the construction does not refute the conclusion about at least one success and does not by itself provide a counterexample to the reverse implication of the criterion based on the sum of conditional success probabilities.

### E.4. A Counterexample to the Criterion Based on the Sum of Conditional Success Probabilities

Let $\Omega=\mathbb N=\{1,2,\ldots\}$, and let $\mathcal A_{\mathrm{fc}}$ be the algebra of finite and cofinite sets. Assign weights

$$
w_n=2^{-(n+1)},\qquad \sum_{n\ge1}w_n=\frac12.
$$

For finite $E$, set $\mu(E)=\sum_{n\in E}w_n$; for a cofinite set, set $\mu(E)=1-\sum_{n\notin E}w_n$. The definition is unambiguous: in an infinite space, a set cannot be both finite and cofinite. The masses are nonnegative, $\mu(\varnothing)=0$, and $\mu(\Omega)=1$.

**Finite additivity.** For two disjoint finite sets, it follows by adding the weights. If a finite set $A$ is disjoint from a cofinite set $B$, then $A\subseteq B^c$ and

$$
\mu(A\cup B)
=1-\sum_{n\in B^c\setminus A}w_n
=\mu(B)+\mu(A).
$$

Two cofinite subsets of an infinite space cannot be disjoint. These cases prove additivity for a pair; induction gives it for every finite disjoint family.

Now take $A_n=\{n\}$. All these events, their finite unions, and their full union $\mathbb N$ belong to $\mathcal A_{\mathrm{fc}}$. For finite $N$,

$$
P_N=\mu(\{1,\ldots,N\})
=\frac12-2^{-(N+1)}
\longrightarrow\frac12.
$$

The event of the first $n-1$ failures is $B_{n-1}=\mathbb N\setminus\{1,\ldots,n-1\}$, with mass $1/2+2^{-n}$. Thus, the conditional probabilities are defined and

$$
q_n=\frac{2^{-(n+1)}}{1/2+2^{-n}}
=\frac1{2^n+2}<2^{-n}.
$$

It follows that $\sum_{n\ge1}q_n<1$, although

$$
\mu\left(\bigcup_{n\ge1}A_n\right)=\mu(\mathbb N)=1.
$$

The finite chain rule remains valid:

$$
\prod_{n=1}^{N}(1-q_n)
=\mu(B_N)=\frac12+2^{-(N+1)}
\longrightarrow\frac12.
$$

But $B_N\downarrow\varnothing$ and $\mu(\varnothing)=0$. Thus, continuity from above fails; equivalently, continuity from below fails for $U_N=\{1,\ldots,N\}\uparrow\mathbb N$. This explains why full mass of the union does not imply divergence of the sum of conditional success probabilities here. The example is completely specified on the algebra; it requires neither ultrafilters nor a choice of extension to all subsets.


[^app_durrett]: Rick Durrett, *Probability: Theory and Examples*, 5th ed. Cambridge University Press, 2019, Theorems 1.1.1 and A.1.3. Author's text: https://sites.math.duke.edu/~rtd/PTE/PTE5_011119.pdf.
