"""Migration Traps, reels 15 to 20, 22, 23: spoken scripts -> episodes/trap_XX/v4/narration.md  (python3 mk/trap_scripts_c.py WORKTREE)"""
import os,sys
D='Examples are invented. SCAITECHS is independent. Nothing here is professional advice.'
# linked page of each reel, a slug in the website's articles/live.json
PAGE={
'trap_15':'insights-mas92-pre-migration-discovery',
'trap_16':'insights-mas92-customisation-rationalisation',
'trap_17':'insights-mas92-openshift-for-maximo-administrators',
'trap_18':'insights-mas92-openshift-monitoring',
'trap_19':'insights-mas92-high-availability-disaster-recovery',
'trap_20':'insights-maximo-integration-upgrade-impact',
'trap_22':'insights-mas92-pre-migration-discovery',
'trap_23':'insights-mas92-upgrade-test-scenarios',
}
R={
'trap_15':('Mei','The SQL You Forgot Is Inside the Application',[
 'The SQL you forgot is inside the application.',
 'Imagine a team that changes the database behind Maximo. They convert every report, and feel ready. But Maximo also keeps SQL in saved queries, conditions, escalations and scripts. In this example, forty pieces are converted, and sixty are still hidden.',
 'The early sign: the plan has one line for SQL, and it only says reports.',
 'This week, list every place where SQL is stored. Then search each one for words that only your old database understands.',
 'Find it first, then convert it. The free guide on the SCAITECHS website has a first query.']),
'trap_16':('Mark','Do Not Convert What You Can Switch Off',[
 'Do not convert what you can switch off.',
 'Imagine two hundred old reports, and a plan to convert them all. Nobody asks who still opens them. In this example, only eighty ran in the last year. The other hundred and twenty cost time and money.',
 'The early sign: the plan counts the reports, but does not say when each one last ran.',
 'This week, check the last use of each report and script. Ask the owner about the rare ones. Then retire, replace, and only then convert.',
 'Switch off first, convert second. The free guide on the SCAITECHS website has four questions.']),
'trap_17':('Mark','It Is Not an Upgrade. It Is a New Way to Run Maximo',[
 'It is not an upgrade. It is a new way to run Maximo.',
 'Imagine a house. The rooms stay the same, but the building is new. Maximo Application Suite runs on OpenShift, with its own tools and updates. In this example, the plan has twelve lines for the application, none for the platform.',
 'The early sign: the plan changes the version, but not one daily task.',
 'This week, add four lines to the plan. Platform, sign-in, storage and updates. Give each line an owner.',
 'Plan the building, not only the rooms. The free guide on the SCAITECHS website translates your old tasks.']),
'trap_18':('Ada','Who Gets the Call at 3 a.m.?',[
 'Who gets the call at three in the morning?',
 'Imagine the new platform, two weeks after go-live. At night a disk fills up, and Maximo stops. The alert goes to a shared mailbox. In this example, nobody reads it for four hours. Each team believes another is on call.',
 'The early sign: you ask who owns the platform at night, and hear two names.',
 'This week, write down one owner, one backup person, and support hours. Send a test alert, and see who answers.',
 'An alert needs a name, not a mailbox. The free guide on the SCAITECHS website lists ten signals.']),
'trap_19':('Ada','A Backup You Never Restored Is a Hope',[
 'A backup you never restored is a hope.',
 'Imagine a backup, green every night for a year. Then the team needs it. The files are there, but the key to the database is missing. In this example, the plan said four hours. After ten hours, Maximo is still down.',
 'The early sign: everybody knows when the backup runs, and nobody knows how long a restore takes.',
 'This week, restore one backup into a separate environment. Measure the time, and list every missing part.',
 'Restore once, and the hope becomes a plan. The free guide on the SCAITECHS website shows what to cover.']),
'trap_20':('Mark','The Interfaces Were Tested Last',[
 'The interfaces were tested last.',
 'Imagine the first morning on the new system. Maximo is ready, but other systems still call the old address. Their messages do not arrive. In this example, the list had eleven interfaces. The logs show twelve.',
 'The early sign: the list comes from memory, and the test is in the final week.',
 'This week, search the access logs for every system that calls Maximo. Write to each partner early. Then test with real messages, good ones and wrong ones.',
 'List them first, and test them early. The free guide on the SCAITECHS website shows what can break.']),
'trap_22':('Ada','No Access, No Progress',[
 'No access, no progress.',
 'Imagine day one. The team is ready, the plan is ready, and nobody can sign in. The accounts are not approved. The database copy is late. There is no test environment. In this example, the real work starts on day sixteen.',
 'The early sign: the plan begins with work, and access is only a note.',
 'This week, make access the first milestone, with an owner and a date. List accounts, copies and environments. Then prove each one works.',
 'Open the door first, then start the clock. The free guide on the SCAITECHS website shows what to ask for.']),
'trap_23':('Ada','Green Means Tested',[
 'Green means tested.',
 'Imagine a status report with ten green lines. The meeting is short, and everybody is happy. Then somebody asks to see the results. In this example, four lines have a test behind them. The other six were finished, but never tested.',
 'The early sign: a green line, with no link to a result.',
 'This week, agree one rule. No evidence, no green. For each line, ask for the expected result, the real result, and the person who accepted it.',
 'Green is a result, not a feeling. The free guide on the SCAITECHS website comes with forty test scenarios.']),
}
if __name__=='__main__':
    for k,(who,title,ps) in R.items():
        d=f'{sys.argv[1]}/episodes/{k}/v4'; os.makedirs(d,exist_ok=True); L=ps+[D,f"I'm {who}, an AI-generated presenter."]
        open(f'{d}/narration.md','w').write(f'# {title}\n\nSpoken script. Presenter: {who} (AI-generated presenter).\n\n## Part 1\n\n'+'\n\n'.join(f'**{who.upper()}:** {x}' for x in L)+'\n')
