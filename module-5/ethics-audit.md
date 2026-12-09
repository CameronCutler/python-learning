# The Ethics Audit: University Course-Selection Chatbot

## Data Check

The chatbot would use course catalogs, degree requirements, student schedules, academic records, prerequisite rules, enrollment information, and students' stated interests or constraints. This data could contain bias: historical course recommendations may reflect existing unequal access, enrollment patterns may underrepresent some majors or groups, and a student's prior grades could encode systemic barriers rather than actual ability or interest.

**Builder action:** I would separate required academic facts from historical enrollment patterns and remove protected demographic attributes unless a documented, approved, and equitable use requires them. I would test recommendations across representative student groups and require regular audits for unequal prerequisite, schedule, or opportunity recommendations.

## Impact Check

Students could receive incorrect degree advice, miss requirements, receive unsuitable workloads, or make costly schedule changes. Students with disabilities, caregivers, work schedules, limited internet access, or first-generation backgrounds could be affected differently if the chatbot assumes uninterrupted daytime availability or ignores alternatives. Overly confident recommendations could encourage students to accept a course sequence that is academically inappropriate.

**Builder action:** I would provide accessible alternative formats and allow students to enter constraints such as work, caregiving, transportation, or disability accommodations. I would compare outcomes for the relevant student groups and display a warning when data is missing or when a recommendation conflicts with a degree rule.

## Transparency Check

Students should know that they are speaking with an AI assistant, not an advisor, and that recommendations may be incomplete or outdated. The chatbot should identify the catalog year, courses, prerequisites, and requirements used to produce a suggestion. It should not imply that it has reviewed a student's full situation when it has access to only partial information.

**Builder action:** I would add a clear disclosure at the start of every conversation and link each recommendation to the relevant course or degree requirement. I would log the data sources and rules used for each answer, label uncertainty, and provide a “summarize for an academic advisor” option.

## Proportionality Check

AI is useful for explaining requirements, comparing general options, and answering common catalog questions. It is not appropriate as the sole decision-maker for degree completion, disability accommodations, exceptions, probation, financial-aid consequences, or complex transfer-credit cases. Automated advice could be correct but still inappropriate for a high-impact educational decision.

**Builder action:** I would keep the AI limited to information and comparison support. The system would automatically hand off uncertain recommendations, prerequisite exceptions, registration conflicts, accessibility needs, and high-impact degree decisions to a trained academic adviser. It should also allow the student to contact an adviser directly and preserve a human-review record.

## Overall Conclusion

This chatbot is proportionate when it expands access to understandable, reliable course information and explicitly routes consequential decisions to people. Regular bias testing, transparent sources, accessible design, and mandatory human handoff are necessary safeguards.