window.SEARCH_INDEX = [
 {
  "t": "Home",
  "u": "index.html",
  "d": "",
  "x": "I'm a senior in the University of Pittsburgh's David C. Frederick Honors College, studying Computer Science and Data Science (B.S. expected May 2027). I work as an AI/ML engineer at Pitt's AWS Cloud Innovation Center, where I built Canvas OLC Insights, an AI course-review tool now in production for Pitt EDGE. Most of my work is applied AI: agent pipelines on AWS, measuring model output against human judgment, and self-hosting open-weight models on research GPUs. I write mostly Python, TypeScript, SQL, and C, and build on Lambda, Step Functions, DynamoDB, and Bedrock. I'm also a TA and peer tutor for Pitt's intro CS and theory courses, and the sole developer of the flight simulator for Pitt's rocketry club. When I'm not building something, I like to draw, play video games, and work out. If you're working on something in these areas, I'd be glad to talk. Video and article from Pitt Digital about Canvas OLC Insights."
 },
 {
  "t": "Gallery",
  "u": "gallery.html",
  "d": "",
  "x": "Sketching Wardrobe Wizard's screens and wizard animation stages at the start of the MLH Hacktoberfest Hack Day. Wardrobe Wizard takes Best Open-Source AI Project at the MLH Hacktoberfest Hack Day. Showing LivingSpaces with my teammates at the BNY Emerging Innovators Hackathon. At the PaTTAN Data Literacy Action Summit, where I led a breakout session for K–12 teachers. With fellow interns at the Pitt Cloud Innovation Center. At my desk at the CIC, working through the OLC Quality Scorecard."
 },
 {
  "t": "AWS Cloud Innovation Center (Pitt): AI/ML Engineer",
  "u": "experience.html#cic",
  "d": "2026 – Present",
  "x": "I build open-source AI tools on AWS for university partners, working with the center's team and an AWS Solutions Architect. Developed and published Canvas OLC Insights, a serverless pipeline (Lambda, Step Functions, DynamoDB, API Gateway, Cognito, Bedrock via Pydantic AI) with a React frontend, cutting a 2–4 hour manual course review to about 3 minutes across 50 rubric objectives. It is now in production for Pitt EDGE. Measured agent output against human reviewers, reaching Cohen's kappa 0.21 (50% exact match) against human–AI collaborative scoring, the tool's target benchmark, across 6 courses. Met weekly with Pitt Digital and EDGE executives and led demos, culminating in a final presentation to about 20 educators and executives. Contributed to an exploratory contract-review prototype for a university partner. Led a breakout session at the PaTTAN Data Literacy Action Summit for about 42 Pennsylvania K–12 teachers on applying data science across classroom subjects. Proposed and deployed an EC2-hosted Minecraft server for all 14 CIC interns, with shell scripts that spin it up and shut it down to control cost."
 },
 {
  "t": "Pitt School of Computing and Information: Undergraduate Teaching Assistant & Peer Tutor",
  "u": "experience.html#ta",
  "d": "2025 – Present",
  "x": "I teach recitations and tutor across Pitt's intro programming and theory sequence. Lead weekly recitation sections of 40+ enrolled students, rotating each semester across Intro to Computing, Intro to Computing for Humanities, Data Structures 1, and Discrete Structures. Hold about 10 hours a week of office hours and spend about 10 more preparing review material and working through assignments in advance. Tutor undergraduates across the same courses, with up to 20 hours a week of open appointments. Certified Tutor, The Association for the Coaching & Tutoring Profession (2026)."
 },
 {
  "t": "Society of Aeronautics and Rocketry (SOAR): Flight Simulator Lead",
  "u": "experience.html#soar",
  "d": "2025 – Present",
  "x": "I'm the sole developer of the club's rocket flight simulator. Own the simulator end to end: design, implementation, and validation. Built a CSV-driven pipeline that processes recorded flight data to compute flight metrics, including apogee. Presented the simulator and its methodology to the Principal EE of SOAR's avionics division."
 },
 {
  "t": "Township of Pine, Pine Community Center: Camp Experience Coordinator",
  "u": "experience.html#pine",
  "d": "Summer 2025",
  "x": " Coordinated camp activities for a group of 20–30 third graders over a 14-week season."
 },
 {
  "t": "Vorp Bioengineering Lab: High School Research Assistant",
  "u": "experience.html#vorp",
  "d": "Jul – Aug 2023",
  "x": " Built a MATLAB tool for mapping MRI images, and explored a machine-learning approach to slice mapping."
 },
 {
  "t": "Code Ninjas Wexford: Code Sensei",
  "u": "experience.html#codeninjas",
  "d": "Aug – Dec 2022",
  "x": " Taught 5–10 kids per weekend shift (about 20 at birthday parties) to code in beginner languages and in Minecraft and Roblox."
 },
 {
  "t": "pptxtractionXL",
  "u": "projects/pptxtractionxl.html",
  "d": "Fall 2026",
  "x": "LLM concept extraction from lecture slides. pptxtractionXL extracts the concepts taught in a lecture deck. A text pass and a vision pass each propose concepts, and the pipeline keeps what they agree on, writing BIO/CoNLL annotations. We self-hosted and benchmarked seven open-weight models (7B to 31B) with vLLM on L40S and Blackwell GPUs through SLURM. The final pipeline reached 0.62 mean F1 against human annotators (computed per lecture deck, then averaged) across 168 lectures in nine computer science courses. Along the way I traced a structured-output setting the server was silently ignoring, and added 68 automated tests. Python, vLLM, SLURM, Gemma 4 31B (text pass), Qwen3-VL-30B (vision pass)"
 },
 {
  "t": "Wardrobe Wizard",
  "u": "projects/wardrobe-wizard.html",
  "d": "October 2026",
  "x": "1st Place, Best Open-Source AI Project, MLH Hacktoberfest Hack Day. Wardrobe Wizard turns a closet into a digital wardrobe, shown as real photos or in a pixelated style, and hands it to Drip the Wizard, a Google Gemma 4 agent that recommends outfits. Recommendations weigh how cohesive the pieces look together, the weather for the week, and personal style. A teammate and I built it at the MLH Hacktoberfest Hack Day at Pitt, hosted by PittCSC, where it won first place in the Best Open-Source AI Project track. Google Gemma 4"
 },
 {
  "t": "LivingSpaces",
  "u": "projects/livingspaces.html",
  "d": "October 2026",
  "x": "BNY Emerging Innovators Hackathon. LivingSpaces is an all-in-one tool for managing household expenses with roommates. You scan and upload shared furniture and record how its cost was split, so deciding who keeps what at move-out is easy. It also tracks monthly utilities, and Chad, an agent powered by Claude Sonnet 5.5, answers questions about your furniture and bills. Two teammates and I built it at the BNY Emerging Innovators Hackathon, outside the official competition track. We worked in feedback from BNY analysts, then gave a Shark Tank style pitch to BNY leadership, which won us headphones. Claude Sonnet 5.5 on Amazon Bedrock"
 },
 {
  "t": "Canvas OLC Insights",
  "u": "projects/canvas-olc-insights.html",
  "d": "2026",
  "x": "AI course-quality review, in production for Pitt EDGE. Reviewing an online course against Pitt's 50-objective quality rubric used to take a person two to four hours. Canvas OLC Insights gathers the evidence from the course and drafts the review in about three minutes, for a human reviewer to check. It runs serverless on AWS: Step Functions orchestrates Lambda functions, DynamoDB stores results, API Gateway and Cognito handle access, and Claude Sonnet 4.6 on Bedrock scores each objective through Pydantic AI, with Claude Haiku 4.5 writing an improvement plan once a review is finalized. The frontend is React and TypeScript. Against human–AI collaborative scoring, its target benchmark, it reached Cohen's kappa 0.21 (50% exact match) across six courses. It is MIT-licensed and in production for Pitt EDGE. Python, AWS Lambda, Step Functions, DynamoDB, S3, API Gateway, Cognito, CloudFront, Bedrock (Claude Sonnet 4.6, Claude Haiku 4.5), Pydantic AI, React, TypeScript"
 },
 {
  "t": "PointyHat",
  "u": "projects/pointyhat.html",
  "d": "Summer 2026",
  "x": "Serverless AI hat search on AWS. PointyHat finds hats from a description or an outfit photo. Step Functions orchestrates eight Lambda functions, including a human-in-the-loop step that asks a clarifying question before searching, and Bedrock vision analyzes outfit photos. I benchmarked three search approaches across five test queries and chose Brave Search with urllib, which averaged about 20 seconds with 14 of 15 results rated highly relevant. It deploys with AWS CDK. AWS Step Functions, Lambda, API Gateway, DynamoDB, S3, CloudFront, Bedrock (Claude Sonnet 4.5), CDK, Docker, Logfire, Brave Search API"
 },
 {
  "t": "Secure File Sharing System",
  "u": "projects/secure-file-sharing.html",
  "d": "Spring 2026",
  "x": "Cryptography and Network Security (CS 1653). On a six-person team, I led development of the resource server for a file-sharing system designed against an active attacker. It uses role-based access control over encrypted sessions (RSA-3072 and AES-256-GCM), signed challenge-response, and sequence-numbered messages to defend against eavesdropping, tampering, impersonation, and replay. The server stores only files that clients have already encrypted. The project scored 98/100 on its implementation phase. Python, RSA-3072, AES-256-GCM"
 },
 {
  "t": "SOAR Flight Simulator",
  "u": "projects/soar-flight-simulator.html",
  "d": "2025 – Present",
  "x": "Rocket flight simulation for Pitt's rocketry club. I'm the sole developer of the flight simulator for the Society of Aeronautics and Rocketry at Pitt, responsible for its design, implementation, and validation. A CSV-driven pipeline processes recorded flight data and computes flight metrics, including apogee. I presented the simulator and its methodology to the Principal EE of SOAR's avionics division. Python, Pygame, and the standard library (csv, math, random, time)"
 }
];
