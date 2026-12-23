"""Migration Traps, first eight reels: spoken scripts -> episodes/trap_XX/v4/narration.md (run in the voice worktree)"""
import os,sys

D='Examples are invented. SCAITECHS is independent. Nothing here is professional advice.'   # the name must not open a paragraph: tts.lexicon then skips the spoken form
DI=D.replace('independent.','independent of IBM.')   # reels that state an IBM rule
R={
'trap_01':('Mark','How Big Is Your Database? Nobody Knew',[
 'How big is your database? Nobody knew.',
 'Imagine a team that builds the new platform first, and measures the old one later. The plan says two hundred gigabytes. In this example, the real system needs five hundred. The disk is full, and the first load stops.',
 'The early sign: the plan has a size, but no date and no source.',
 'This week, ask for four numbers. The size of the database, its growth in a year, the largest tables, and the attachments.',
 'Measure first, then build. The sizing guide is free on the SCAITECHS website.']),
'trap_02':('Mei','They Counted Names, Not People at Work',[
 'They counted names, not people at work.',
 'Imagine a system with one thousand user accounts, and a licence plan that starts from that list. But some users take licence points only while they are logged in. At the busiest hour of this example, that is three hundred people.',
 'The early sign: everybody quotes the number of accounts, and nobody can name the busiest hour.',
 'This week, check that login tracking is on. Then measure through your busy periods, with month end included.',
 'Count the peak, not the names. The free guide on the SCAITECHS website shows how.']),
'trap_03':('Mark','The Platform Was Ready. The Workload Was Not Invited',[
 'The platform was ready. The workload was not invited.',
 'Imagine a team that tests an empty system. Every screen opens in two seconds. Then go-live brings the users, the reports, the scheduled jobs and the interfaces, all at once. In this example, the same screen now needs twenty seconds.',
 'The early sign: the test report shows the speed, but not how many people were working.',
 'This week, write down your busiest hour. Then replay it before go-live, on a database of real size.',
 'Invite the workload early. The free guide on the SCAITECHS website shows the test, step by step.']),
'trap_07':('Mei','Same Column Name. Different Meaning',[
 'Same column name. Different meaning.',
 'Imagine two systems, and both have a column called status. In the old one, open means approved. In the new one, open means nobody has looked at it yet. The names match, so the load gives no error. But the meaning is lost.',
 'The early sign: the mapping sheet is full of column names, and has no descriptions.',
 'This week, take one important table. Read how the application describes each column, and which values it allows. Then check the real data.',
 'Map the meaning, not the name. The free guide is on the SCAITECHS website.']),
'trap_08':('Mei','Every Row Arrived. The Data Was Still Wrong',[
 'Every row arrived. The data was still wrong.',
 'Imagine ten thousand rows leave, and ten thousand come in. The report is green. But a count cannot look inside a row. In this example, dates move by one day, long texts are cut, and the order total changes.',
 'The early sign: a row count is the only proof that anybody shows.',
 'This week, take one table. Compare the totals, the first and last dates, and the length of the texts. Then ask a business owner to check a few records.',
 'Count the rows, then prove the content. The free guide is on the SCAITECHS website.']),
'trap_13':('Mark','Two Big Changes, One Weekend',[
 'Two big changes, one weekend.',
 'Imagine a team that upgrades Maximo and changes the database engine together. On Monday, one report is wrong. Is it the upgrade, or the new database? Two teams now search for one error. And IBM does not support a change of engine during the upgrade.',
 'The early sign: both changes share one line in the plan, and one date.',
 'This week, split that line in two. Decide which change goes first. Prove it, and only then start the second.',
 'One change at a time, so each error has one cause. The free guide is on the SCAITECHS website.']),
'trap_21':('Mark','The Date Came First. The Plan Came Later',[
 'The date came first. The plan came later.',
 'Imagine a team that promises go-live in twenty weeks. Then somebody adds up the work. Data, tests and approvals must follow one another. In this example, that chain needs thirty weeks.',
 'The early sign: everybody knows the date, but nobody can name the longest chain of work.',
 'This week, list every step that waits for another step. Add up the longest chain. Then rehearse, and replace each guess with a measured time.',
 'Measure the work, then promise the date. The free guide on the SCAITECHS website has the five steps.']),
'trap_24':('Mark','Who Can Say Stop?',[
 'Who can say stop?',
 'Imagine the go-live weekend. The load is late, and the checks are not finished. Everybody waits for somebody to decide. In this example, going back takes six hours, and only four are left. The way back is closed.',
 'The early sign: the plan has a start and a finish, but no last hour to turn back.',
 'This week, agree three things. The rules that mean stop, the one person who decides, and the last safe hour. Then rehearse the way back, with a clock.',
 'Decide before the weekend, not during it. The free guide is on the SCAITECHS website.']),
}
if __name__=='__main__':
    OUT=sys.argv[1]
    for k,(who,title,ps) in R.items():
        d=f'{OUT}/episodes/{k}/v4'; os.makedirs(d,exist_ok=True); L=ps+[DI if k in('trap_02','trap_13') else D,f"I'm {who}, an AI-generated presenter."]
        open(f'{d}/narration.md','w').write(f'# {title}\n\nSpoken script. Presenter: {who} (AI-generated presenter).\n\n## Part 1\n\n'+'\n\n'.join(f'**{who.upper()}:** {x}' for x in L)+'\n')
