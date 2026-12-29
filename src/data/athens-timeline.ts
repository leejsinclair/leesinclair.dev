/**
 * Milestones from Solon to the point where historians broadly agree Athens was a democracy.
 * Shown by `AthensTimeline.astro` on every essay whose frontmatter sets `athensTimeline`.
 * Checked against the Athenian Constitution (Kenyon) and research/athenian-democracy-birth/.
 */
export interface AthensMilestone {
  /** Year BC, used for ordering and highlighting. */
  year: number;
  /** The date as shown to readers. */
  when: string;
  title: string;
  text: string;
}

export const athensMilestones: AthensMilestone[] = [
  {
    year: 594,
    when: "594 BC",
    title: "Solon ends enslavement for debt",
    text: "Both sides accept him as mediator. He bans loans secured on a person and frees those already enslaved.",
  },
  {
    year: 594,
    when: "594 BC or a few years later",
    title: "One set of laws for rich and poor",
    text: "In his own poem, Solon says he wrote laws alike for the lowly and the noble. Property, no longer birth, is the test for office.",
  },
  {
    year: 594,
    when: "594 BC or a few years later",
    title: "The poorest join the assembly and the courts",
    text: "Later writers say the poorest citizens gained a place in both, and that verdicts could be appealed to a jury. They also credit Solon with a Council of 400, which some historians doubt.",
  },
  {
    year: 561,
    when: "About 561 BC",
    title: "Peisistratus seizes power",
    text: "He and his sons rule as tyrants, with interruptions, for about fifty years.",
  },
  {
    year: 510,
    when: "510 BC",
    title: "The tyrants are driven out",
    text: "A Spartan army expels the family. Leading Athenians start competing for power again.",
  },
  {
    year: 508,
    when: "508 or 507 BC",
    title: "Trittyes and ten new tribes",
    text: "Cleisthenes groups Attica's villages and neighbourhoods (demes) into thirty trittyes. Each new tribe gets one from the city, one from the coast and one from inland.",
  },
  {
    year: 508,
    when: "508 or 507 BC",
    title: "The Council of Five Hundred",
    text: "Each tribe sends fifty men, so citizens from different regions share the work of government.",
  },
  {
    year: 501,
    when: "About 501 BC",
    title: "Ten elected generals",
    text: "Military command is shared too, with one general elected from each tribe.",
  },
  {
    year: 488,
    when: "488 or 487 BC",
    title: "The first ostracism",
    text: "Citizens vote to send a powerful man away for ten years.",
  },
  {
    year: 487,
    when: "487 or 486 BC",
    title: "Archons chosen by lot",
    text: "The city's old chief officials are now drawn by lot from a list of candidates.",
  },
  {
    year: 462,
    when: "462 or 461 BC",
    title: "Ephialtes strips the Areopagus",
    text: "This old council of former archons loses its guardianship of the constitution. Its powers pass to the Council of Five Hundred, the assembly and the courts.",
  },
  {
    year: 457,
    when: "457 or 456 BC",
    title: "The archonship opens up",
    text: "Men of the third property class can now be archons. The poorest are still formally shut out.",
  },
  {
    year: 451,
    when: "451 or 450 BC",
    title: "Citizenship narrows",
    text: "On Pericles' proposal, only people with two citizen parents count as citizens. Around this time he also brings in pay for jurors.",
  },
  {
    year: 450,
    when: "By about 450 BC",
    title: "Broad agreement: a democracy",
    text: "Historians differ on the start. Paul Cartledge says Cleisthenes. Kurt Raaflaub says Ephialtes and the changes that followed. By now both would call Athens a democracy, though women, slaves and resident foreigners had no vote.",
  },
];

export const athensTimelineCopy = {
  jumpLink: "See this period on the timeline",
  heading: "From Solon to Democracy",
  period: (from: number, to: number) =>
    `The gold entries fall in the period this essay covers, ${from} to ${to} BC.`,
  runsOn: "The essay carries on after the timeline ends.",
  /** Read out by screen readers on each highlighted milestone. */
  coveredLabel: "In this essay's period",
  /** Contains markup: titles are set in <cite>. */
  sourcesHtml:
    "Most dates are conventional, and several are disputed. Main sources: Solon, fr. 36, and the <cite>Athenian Constitution</cite>, chapters 3, 5 to 9, 14, 19, 21, 22 and 25 to 27. The historians' views come from P. J. Rhodes' review of <cite>Origins of Democracy in Ancient Greece</cite>.",
};
