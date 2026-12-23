"""Migration Traps, reels 4, 5, 6, 9, 10, 11, 12, 14: spoken scripts -> episodes/trap_XX/v4/narration.md  (python3 mk/trap_scripts_b.py WORKTREE)"""
import os,sys
D='Examples are invented. SCAITECHS is independent. Nothing here is professional advice.'
DI=D.replace('independent.','independent of IBM.')   # trap_11 names an IBM tool
# linked page of each reel, a slug in the website's articles/live.json
PAGE={
'trap_04':'guides-mas92-sizing',
'trap_05':'insights-maximo-to-mas92-guide-03-execution-cutover',
'trap_06':'insights-maximo-doclinks-archive',
'trap_09':'insights-maximo-oracle-ddl-to-db2',
'trap_10':'insights-sql-server-oracle-two-way-migration',
'trap_11':'insights-scenario-university-upgrade-asset-quality',
'trap_12':'insights-maximo-to-mas92-guide-01-strategy-scope',
'trap_14':'insights-mas92-birt-cognos-reports-to-db2',
}
R={
'trap_04':('Mark','Your Old Server Size Is Not Your New Cluster Size',[
 'Your old server size is not your new cluster size.',
 'Imagine a new car park with forty spaces, like the old one. But twenty are taken before anyone arrives. A cluster works the same way. In this example, forty cores are copied from the old server, and the platform needs twenty.',
 'The early sign: the new design has the same numbers as the old.',
 'This week, measure the real work at your busiest hour. Then add what the platform needs, and room to grow.',
 'Size the work, not the old box. The free sizing guide on the SCAITECHS website shows every sum.']),
'trap_05':('Mark','The Test Environment Lied to You',[
 'The test environment lied to you.',
 'Imagine a test with five percent of the data. It takes one hour. So the plan says twenty hours for everything. Then a rehearsal uses a full copy. In this example, it needs thirty-one hours, and the weekend has only thirty.',
 'The early sign: somebody calculated the time, and nobody measured it.',
 'This week, book a rehearsal with a full copy. Note the time of every step, and compare the total with your weekend.',
 'A sample checks the steps. Only a full copy tells the time. The free guide on the SCAITECHS website explains three rehearsals.']),
'trap_06':('Mei','Attachments: The Data Nobody Counts',[
 'Attachments: the data nobody counts.',
 'Imagine a team that moves the database, and forgets the folder next to it. Photos, drawings and certificates often sit on another server. In this example, the database needs two hundred gigabytes, and the files six hundred. The links arrive, but the files do not open.',
 'The early sign: the plan says attachments, with no number and no size.',
 'This week, count the files, and add up their size. Check that each link finds its file. Then plan the first copy early.',
 'Count first, then move early. The free guide on the SCAITECHS website has the queries.']),
'trap_09':('Mei','One Date Type Became Three',[
 'One date type became three.',
 'Imagine an old database with one type for every date. The new one has three. A date, a time, or both together. Somebody chooses the first one for every column. In this example, a visit at half past two keeps its day, and loses its hour.',
 'The early sign: after a test load, many times show midnight.',
 'This week, list your date columns. For each, ask what people need. The day, the hour, or both? Then choose the type.',
 'Choose by meaning, not by the old type. The free guide on the SCAITECHS website has the rules.']),
'trap_10':('Mei','Empty Is Not Nothing',[
 'Empty is not nothing.',
 'Imagine two letterboxes. One holds an empty envelope. The other holds no envelope at all. Some databases see a difference, and others do not. So the same search can give another answer. In this example, it found forty records before, and now none.',
 'The early sign: a list is shorter than before, and there is no error.',
 'This week, take one search for empty fields. Run it on both databases. Test an empty text and a missing value, in searches and in conditions.',
 'Test both kinds of empty. The free guide on the SCAITECHS website shows an example.']),
'trap_11':('Mei','You Moved Ten Years of Mistakes',[
 'You moved ten years of mistakes.',
 'Imagine a house move. Nobody opens the boxes, so the broken cups travel too. Data does the same. In this example, two thousand duplicate assets arrive, and five hundred have no location.',
 'The early sign: somebody says, we will clean it later.',
 "This week, run Maximo's Integrity Checker, in report mode. It finds faults in the structure, not wrong facts. So count the duplicates and the gaps too. Then ask the business owners to correct them in the old system.",
 'Clean first, then move. The free example on the SCAITECHS website shows the steps.']),
'trap_12':('Mei','Do You Need All This History?',[
 'Do you need all this history?',
 'Imagine twenty years of closed work orders. Nobody decides, so everything moves. The load takes longer, and there is more to check. In this example, people open only the last five years.',
 'The early sign: you ask who owns the old records, and nobody answers.',
 'This week, sit down with the owner and make three lists. What to move, what to archive, and what to delete. Before you delete anything, check how long it must be kept.',
 'Decide first, then move. The free guide on the SCAITECHS website shows how to write each rule.']),
'trap_14':('Mark','The Script Ran. That Is Not a Test',[
 'The script ran. That is not a test.',
 'Imagine a report script, converted for a new database. It runs without an error. In this example, the old script finds nine hundred work orders. The new one, on the same data, finds eight hundred and fifty. Fifty are missing.',
 'The early sign: the team counts the scripts that ran, not the results that agree.',
 'This week, take one script, and freeze a copy of the data. Run both versions, and compare in both directions.',
 'No error is not proof. The same result is. The free guide on the SCAITECHS website shows the method.']),
}
if __name__=='__main__':
    for k,(who,title,ps) in R.items():
        d=f'{sys.argv[1]}/episodes/{k}/v4'; os.makedirs(d,exist_ok=True); L=ps+[DI if k=='trap_11' else D,f"I'm {who}, an AI-generated presenter."]
        open(f'{d}/narration.md','w').write(f'# {title}\n\nSpoken script. Presenter: {who} (AI-generated presenter).\n\n## Part 1\n\n'+'\n\n'.join(f'**{who.upper()}:** {x}' for x in L)+'\n')
