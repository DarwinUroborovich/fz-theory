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
