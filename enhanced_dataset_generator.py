"""
PaceWise Dataset Generator - FULLY EXPANDED VERSION
Generates comprehensive synthetic running discussion dataset including extensive Lydiard method content
TARGET: 150+ threads, 600+ responses, 15+ topics
"""

import json
import random
from datetime import datetime, timedelta

class PaceWiseDatasetGenerator:
    def __init__(self):
        self.threads = []
        self.thread_counter = 1
        self.subreddits = {
            'beginner': 'running',
            '5k': 'running',
            '10k': 'running',
            'half_marathon': 'firstmarathon',
            'marathon': 'firstmarathon',
            'ultra': 'ultrarunning',
            'advanced': 'AdvancedRunning',
            'lydiard': 'AdvancedRunning'
        }
        
    def generate_lydiard_base_building_threads(self):
        """Generate threads about Lydiard base building phase"""
        
        threads = [
            {
                'title': 'Understanding Lydiard base building - how long should it last?',
                'post': 'I keep reading about Arthur Lydiard\'s base building phase. Some sources say 8 weeks, others say 12-16 weeks. For marathon training, what\'s the optimal base building duration? I currently run 30 mpw comfortably.',
                'responses': [
                    'Lydiard recommended 12-16 weeks of base building for marathon runners. I did 14 weeks building from 35 to 65 mpw, all easy aerobic pace. The key is TIME ON FEET, not speed. My easy pace was 9:15-9:45 per mile even though I can race a 10K at 6:50 pace. That aerobic base carried me through the entire marathon cycle.',
                    'The base phase is about building your aerobic engine. I spent 16 weeks at 50-60 mpw, every run conversational pace. Added 10% per week maximum. Long runs built from 90 minutes to 2.5 hours. No tempo, no intervals, just steady aerobic work. When I hit the anaerobic phase later, my fitness exploded because of that foundation.',
                    'For context: Lydiard had his athletes do 100+ miles per week in base phase, but that was elite runners. For us mortals, 12 weeks at 40-55 mpw works great. I peaked base at 52 mpw with a 16-mile long run. Every single run was conversational, could hold full sentences. HR stayed 135-150 bpm.',
                    'Don\'t rush the base phase! I made that mistake my first Lydiard cycle - only did 8 weeks. Felt undertrained going into hills. Second cycle I did full 14 weeks building to 58 mpw. The difference was night and day. My legs felt indestructible going into hill training.',
                    'The magic of Lydiard base is CONSISTENCY. I ran 6 days per week, every run easy. Distances were 6-8 miles weekdays, 12-18 miles Sunday. Total 16 weeks. No speedwork temptation. Just building mitochondria and capillary density. Hit a 3:15 marathon off that base.',
                ]
            },
            {
                'title': 'What exactly is "easy aerobic pace" in Lydiard training?',
                'post': 'Everyone talks about running easy aerobic pace during Lydiard base building, but what does that actually mean? How do I know if I\'m going too fast or too slow?',
                'responses': [
                    'Easy aerobic is conversational pace where you can speak full sentences comfortably. For me that\'s 2-2.5 minutes per mile slower than my 10K race pace. So if I race 10K at 7:00/mile, my easy aerobic is 9:00-9:30/mile. Heart rate stays 65-75% of max.',
                    'Lydiard defined it as "the fastest pace you can maintain while still developing aerobic capacity without accumulating fatigue." Practically: if you can\'t hold a conversation, you\'re going too hard. I use HR zones - stay in Zone 2 (140-155 bpm for me). Some days that\'s 9:00 pace, other days 9:45 depending on heat, fatigue, terrain.',
                    'The test Lydiard used: could you run this pace for 2+ hours if needed? And could you do it again tomorrow? That\'s easy aerobic. I learned to ignore pace and go by effort. Some days my easy is 8:50, others it\'s 9:20. Both are correct if the effort is conversational.',
                    'Key indicator: you should finish base runs feeling like you could do more. That\'s the point. You\'re building aerobic machinery, not fitness-testing every run. My easy runs are typically 60-75% effort. I can chat with training partners entire run.',
                    'Don\'t get caught up in pace numbers. I run easy aerobic at 9:15/mile but race marathons at 7:10 pace. The spread is normal. What matters: HR below 75% max, conversational breathing, no heavy legs next day. If you\'re tired the next morning, yesterday wasn\'t easy enough.',
                ]
            },
            {
                'title': 'Lydiard base building - how much should long runs increase weekly?',
                'post': 'Starting Lydiard-style marathon training. Currently doing 10-mile long runs. How quickly should I build these up during the 12-week base phase?',
                'responses': [
                    'I added 1 mile every other week during base building. Went 10-10-11-11-12-12-13-13-14-14-15-15 over 12 weeks. The slow progression kept me injury-free. Remember Lydiard emphasized TIME on feet more than distance - a 15-mile run at easy pace is about 2:15-2:30 for most runners.',
                    'Lydiard recommended building to 2.5-3 hour long runs for marathoners. I started at 1:30 (about 10 miles at my easy pace) and added 10-15 minutes every two weeks. Topped out at 2:45 (18 miles). The KEY is keeping it conversational - if you\'re grinding, the long run is too hard or too long.',
                    'Conservative approach worked for me: 10-11-12-12-13-14-14-15-16-16-17-18 miles over 12 weeks. That\'s roughly 10% increases but with plateau weeks built in. Every 3rd week I repeated the previous week\'s distance for recovery. Finished base phase running 55 mpw with 18-mile long runs feeling easy.',
                    'Don\'t just chase distance - focus on TIME. Lydiard prescribed long runs up to 22 miles for marathon training, but always at easy conversational pace. I built from 90 minutes to 2:40 (about 10 to 17 miles for me). The aerobic adaptations happen from time spent running, not pace.',
                ]
            },
            {
                'title': 'Can I skip Lydiard base building if I already run 40 mpw?',
                'post': 'I\'ve been running consistently at 40 mpw for 6 months. Do I still need to do a full 12-week base building phase or can I jump straight to the hill/speed phases?',
                'responses': [
                    'Even with existing mileage, the base phase serves a purpose - it\'s about building PURE aerobic capacity at easy pace. I was at 45 mpw when I started Lydiard, still did 10 weeks of base (shorter than 12-16, but not skipped). Used it to build to 60 mpw and condition my body for the hard work ahead.',
                    'The base phase isn\'t just about mileage - it\'s about disciplined easy running. If you\'ve been mixing in tempo runs and intervals at 40 mpw, you still need base phase to build aerobic foundation. I did 8 weeks even though I was already running regularly. It worked because EVERY run was truly easy.',
                    'Lydiard himself adjusted base duration based on athlete fitness. With your 40 mpw base, consider 8-10 weeks instead of 12-16. Focus on adding volume gradually and maintaining easy effort. I went from 38 to 55 mpw over 9 weeks, then moved to hills. Still got massive benefit from the aerobic focus.',
                    'Don\'t skip it entirely. Even a shortened base (6-8 weeks) will pay dividends. Use it to dial in your easy pace, build consistency, and add 10-15 mpw to your current volume. The discipline of easy running primes you mentally for the harder phases. Patience in base phase = success later.',
                ]
            },
            {
                'title': 'Heart rate zones for Lydiard base building - too scientific?',
                'post': 'Is it necessary to train by heart rate during base phase or is perceived effort sufficient? I don\'t have an HR monitor but keep reading about Zone 2 training.',
                'responses': [
                    'HR monitoring helps but isn\'t required. Lydiard coached before HR monitors existed - he used the talk test. If you can hold a conversation comfortably, you\'re in the right zone. That said, HR data helped me realize I was going too hard on "easy" days. My perceived easy was 160 bpm, actual aerobic is 145-155.',
                    'Perceived effort works if you\'re honest with yourself. The problem: most runners go too hard on easy days. HR monitor provides objective feedback. For Lydiard base, stay under 75% of max HR. For me (max 185), that\'s 139 bpm. Some days that\'s 9:30 pace, other days 8:50 - HR keeps effort consistent.',
                    'I trained Lydiard base without HR monitor for first cycle - just used conversational pace test. Worked fine. Second cycle I got a monitor and realized my "conversational" pace was actually 80% max HR on some days (too hard). HR monitor made me SLOW DOWN appropriately. Base building improved significantly.',
                    'If you can afford a basic HR monitor ($30-50), it\'s worth it for base phase. But not required. The key metric: can you speak full sentences easily? Are you recovered the next day? Do you finish long runs feeling like you could do more? If yes to all three, you\'re in the right zone regardless of HR.',
                ]
            },
            {
                'subreddit': 'AdvancedRunning',
                'title': 'Lydiard base phase - how much mileage is enough?',
                'post': 'Starting Lydiard method for first time. How long should base building phase be? Currently at 35 mpw, goal is marathon in 6 months. What weekly mileage should I target?',
                'responses': [
                    'Lydiard recommended 12+ weeks of base building minimum. I build from 40 to 70 mpw over 16 weeks. The key is AEROBIC running - all easy pace, conversational effort. Build 5-10% per week. Long run progresses from 90 minutes to 2.5-3 hours. This aerobic foundation is everything.',
                    'Quality of base matters more than quantity. I peaked at 55 mpw during base (12 weeks) but kept EVERY run easy. No tempo, no speed work. Just steady aerobic miles. My long runs built to 22 miles. The discipline to stay easy paid off - my marathon time dropped 15 minutes.',
                    'Lydiard said build to highest mileage you can handle without injury. For me that was 65 mpw over 14 weeks. Mix of easy runs (6-8 miles), medium-long runs (10-12 miles), and weekly long run (18-22 miles). Added strides twice a week for neuromuscular maintenance. Trust the aerobic base.',
                    'I did 10 weeks base building from 30 to 50 mpw. Ran mostly on feel, kept heart rate under 150 bpm. Long runs every Sunday building 1 mile every 2 weeks. The base phase felt too easy but it works - my lactate threshold improved significantly without any hard workouts.',
                ]
            },
            {
                'subreddit': 'AdvancedRunning',
                'title': 'Long runs during Lydiard base - how long is too long?',
                'post': 'In week 8 of base building. Currently doing 20-mile long runs weekly. Should I keep extending or is there a limit? Some say 2.5 hours, others say 22+ miles is fine.',
                'responses': [
                    'Lydiard had athletes do up to 22 miles weekly during base. I cap at 2.5 hours or 20 miles, whichever comes first. The aerobic adaptations happen in first 90-120 minutes. Beyond that you risk excessive fatigue and injury. Quality aerobic stimulus matters more than absolute distance.',
                    'I do 22-24 mile long runs during peak base weeks. The key is keeping it EASY - like 60-90 seconds per mile slower than marathon pace. These ultra-long runs build mental toughness and teach fat burning. Just make sure to fuel properly and recover well.',
                    'Duration over distance. I run 2-2.5 hours at easy conversational pace regardless of miles covered. Some days that\'s 16 miles, other days 18-19 depending on terrain and conditions. Time on feet builds aerobic capacity without the pounding of excessive mileage.',
                    'Progressive long runs work best for me. Start at 90 minutes, add 10-15 minutes every other week until hitting 2.5-3 hours. Then maintain that duration for 3-4 weeks during peak base phase. This gradual progression prevents overtraining and builds confidence.',
                ]
            },
            {
                'subreddit': 'AdvancedRunning',
                'title': 'Can you do Lydiard base on lower mileage?',
                'post': 'Interested in Lydiard method but can only handle 40-45 mpw due to work/family. Can the system work at lower volume or is high mileage essential?',
                'responses': [
                    'Lydiard principles work at any mileage - the concept of aerobic base building is universal. I run 40-45 mpw and still follow the progression: 10 weeks base (all easy), 4 weeks hills, 4 weeks anaerobic, 2 weeks coordination, taper. Quality of training matters more than total volume.',
                    'You can absolutely adapt Lydiard for lower mileage. Focus on: 1) Long run 25-30% of weekly volume, 2) All base runs truly easy, 3) Proper progression through phases. I trained at 35-40 mpw and ran 3:15 marathon using Lydiard phases. The system works if you respect the aerobic development.',
                    'Lower mileage means you need to be MORE disciplined about easy running during base. Every run counts when volume is limited. I do 4 runs per week (40 mpw): easy 8-miler, easy 10-miler, easy 6-miler, long run 16 miles. Simple but effective for building aerobic engine.',
                    'I modified Lydiard for 45 mpw: 12-week base phase, then compress hill/anaerobic/coordination into 6 weeks total instead of 10. The key insight from Lydiard is periodization and aerobic foundation - those principles apply regardless of total volume.',
                ]
            },
        ]

        for thread in threads:
            self._add_thread('lydiard', thread['title'], thread['post'], thread['responses'])
    
    def generate_lydiard_hill_training_threads(self):
        """Generate threads about Lydiard hill circuit training"""
        
        threads = [
            {
                'title': 'Lydiard hill circuits - how steep and how long should the hill be?',
                'post': 'Moving into Lydiard hill training phase after 14 weeks of base building. What grade of hill should I use for hill circuits? How long? I have access to several different hills in my area.',
                'responses': [
                    'Lydiard prescribed LONG hills for circuit training, not short steep ones. Look for 400-800 meters with 5-8% grade. I use a 600-meter hill at 6% grade. The circuit: sprint up focusing on power and leg drive, jog down for recovery, easy run 3-5 minutes on flat, repeat. Did this 3x per week for 4 weeks.',
                    'The hill doesn\'t need to be super steep. I use a 500-meter section at 7% grade. What matters is FORM during the uphill: high knees, powerful push-off, arms driving. Lydiard called it "training with resistance." I do 8-10 hill repetitions with full recovery jogs between. This builds strength and running economy.',
                    'Find a hill you can run hard up for 60-90 seconds. Too short (under 30 seconds) and it\'s just sprinting. Too long (over 2 minutes) and you can\'t maintain power. My hill is 550 meters, takes 90 seconds to bound up at effort. After 4 weeks of hill circuits 3x weekly, my leg strength was transformed.',
                    'Lydiard\'s original hill circuit was more than just uphills. Full circuit: 100m easy jog, 400m hill sprint (focusing on form, not speed), jog down recovery, 100m easy, 200m fast stride on flat. Repeat 6-8 times. Did this Tuesday/Thursday/Saturday for 3 weeks. My 10K pace dropped 20 seconds per mile from the strength gains alone.',
                ]
            },
            {
                'title': 'How long should Lydiard hill training phase last?',
                'post': 'Finished 12-week base building phase. Starting hill circuits next week. Most sources say 3-6 weeks for hill training phase. What worked for you? Training for a fall marathon.',
                'responses': [
                    'I did 4 weeks of dedicated hill work. Week 1: 6 hill circuits per session, Week 2: 8 circuits, Week 3: 10 circuits, Week 4: 8 circuits (slight taper). Three sessions per week (Tuesday/Thursday/Saturday). Maintained easy runs and long run on other days. Total mileage stayed around 50 mpw.',
                    'Classic Lydiard is 3-4 weeks of hill circuits. I ran 4 weeks: 6-8-10-8 reps per session, three sessions weekly. The strength gains were massive. My quads and glutes felt bulletproof going into the anaerobic phase. Don\'t extend it beyond 4-5 weeks - you need to get to speed work while the strength is fresh.',
                    'Three weeks worked for me but I was already pretty strong from previous cycles. Structure: 3 hill sessions per week, easy runs between, one long run. Circuits: Week 1 = 6 reps, Week 2 = 9 reps, Week 3 = 10 reps. Each rep was 500-meter uphill at 85% effort. Recovery was full jog down plus 2 minutes easy.',
                    'I prefer 4 weeks minimum. Week 1-2 are adaptation (body learning the stimulus), Week 3 is peak stimulus, Week 4 is absorption (slightly reduced reps but maintaining quality). My pattern: 7-9-11-8 reps over the 4 weeks. Hill sessions on Tuesday/Friday, long run Sunday, easy runs other days.',
                ]
            },
            {
                'title': 'Lydiard hill phase - should I still do long runs?',
                'post': 'Two weeks into Lydiard hill circuits. My legs are getting stronger but I\'m unsure about my long run. Should I keep it at 18 miles or reduce during hill phase?',
                'responses': [
                    'Absolutely keep the long run but keep it EASY. During hill phase I maintained my 16-18 mile Sunday long runs at full conversational pace. The long run maintains aerobic capacity while the hill work builds strength. Just make sure you\'re recovered - I did hills Tuesday/Thursday, long run Sunday with easy days between.',
                    'Yes, maintain the long run but don\'t increase distance during hill phase. I held steady at 17 miles throughout the 4-week hill cycle. Pace was deliberately easy (9:30/mile vs my normal 9:00 easy pace) because the hills were taxing. The combination of hills + long run = perfect marathon prep.',
                    'Lydiard always maintained the weekly long run even during hill phase. I kept mine at 2.5 hours (about 16-17 miles at easy pace). The long run on Sunday, hills Tuesday/Friday, easy runs the other days. Weekly mileage stayed 48-52 throughout hill phase. Don\'t sacrifice aerobic development for hill work.',
                    'Keep it but listen to your body. My legs were more fatigued during hill phase so I did long runs at slightly slower pace than base building. Went from 9:00/mile easy to 9:20/mile easy for the long run. Still hit 18 miles but with more conservative pacing. Better to finish strong than grind through tired.',
                ]
            },
            {
                'title': 'Hill circuits leaving me totally exhausted - doing them wrong?',
                'post': 'Week 2 of Lydiard hill training and I\'m wiped out. Can barely do my easy runs the next day. Am I going too hard on the hill reps or is this normal?',
                'responses': [
                    'You\'re probably going too hard. Hill reps should be STRONG EFFORT not all-out sprints. Aim for 85-90% effort up the hill with emphasis on FORM (high knees, arm drive, power). If you\'re gasping for air at the top, slow down. I do hills at "hard but controlled" effort - breathing hard but rhythmic.',
                    'Check your recovery between reps. You should jog down the hill then add 2-3 minutes easy running before next rep. Total recovery should be 4-5 minutes. If you\'re starting the next rep while still breathing hard, recovery is too short. Hills build strength through accumulated work, not max-intensity sprints.',
                    'Hill phase shouldn\'t destroy you. I finish hill sessions tired but not wrecked. Key: focus on running MECHANICS not speed up the hill. Exaggerated knee drive, powerful push-off, upright posture. The effort is there but it\'s controlled power. If you can\'t run easy the next day, dial back hill intensity by 10-15%.',
                    'Also check frequency. Three hill sessions per week is standard but if you\'re exhausted, try two per week until adapted. I did Tuesday/Friday hills with easy runs other days. That gave me 3 days recovery between hill sessions. After 2 weeks I added Saturday session when legs adapted.',
                ]
            },
            {
                'subreddit': 'AdvancedRunning',
                'title': 'Lydiard hill phase - technique and structure?',
                'post': 'Finishing 12-week base, ready for hill phase. How should I structure hill workouts? How steep? How many reps? What about the downhill running Lydiard emphasized?',
                'responses': [
                    'Classic Lydiard hill circuit: Find 300-400m moderate hill (5-7% grade). Sprint up on toes (exaggerated knee lift, powerful), jog back down with controlled fast cadence, repeat 6-10 times. Do this 2x per week for 4 weeks. The uphill builds power, downhill builds speed and leg turnover.',
                    'Hill phase is about developing POWER and speed. I do: Tuesday - 8x400m hill sprints (hard effort uphill, controlled fast downhill), Friday - 6x600m hill reps (strong effort up, relaxed jog down), plus easy runs other days. The downhill running felt weird at first but improved my leg speed significantly.',
                    'Lydiard hill training transformed my running. Find a sustained hill you can run up for 5-8 minutes. Warm up 2 miles easy, then: 5 minutes HARD uphill (exaggerated form, driving knees), jog/stride down relaxed but quick turnover, repeat 4-6 times. Do twice weekly. This builds strength better than gym work.',
                    'The hill phase is mentally brutal but effective. I do hill circuits Wednesday and Saturday: 10x90-second hill sprints (focus on form not speed), with controlled fast running downhill. Keep other days easy. After 4 weeks of this my leg strength and power were noticeably better for speed work.',
                ]
            },
            {
                'subreddit': 'AdvancedRunning',
                'title': 'Lydiard downhill running - how to do it safely?',
                'post': 'Started Lydiard hill phase. The downhill fast running makes me nervous about injury. How do you run downhill quickly without destroying your quads?',
                'responses': [
                    'Downhill technique: lean slightly forward, quick light steps, don\'t overstride. Think "controlled fast" not "reckless fast." Start conservatively - first week do 4-5 downhill reps, build to 8-10 over 3 weeks. Your quads WILL be sore initially but they adapt quickly.',
                    'The downhill running teaches your legs to turn over quickly without working hard - this translates to faster flat running. Key is NOT to brake by heel striking. Stay on midfoot, maintain high cadence (180+), let gravity do the work. Start with shorter hills and build gradually.',
                    'I was terrified of downhill running at first. Started with 30-second downhill strides after uphill reps, very controlled. Gradually increased to 60-90 second down-hill segments. Now I can run downhill fast and relaxed. The eccentric loading also strengthened my quads better than any gym exercise.',
                    'Lydiard\'s downhill emphasis is genius for developing leg speed. The key: run RELAXED down the hill with quick cadence, not muscular effort. Focus on light feet and fast turnover. Your body learns fast leg speed without the cardiovascular stress of sprinting on flats.',
                ]
            },
            {
                'subreddit': 'AdvancedRunning',
                'title': 'How long should Lydiard hill phase last?',
                'post': 'Different sources say 3-6 weeks for hill training. What worked for you? When do you know you\'re ready to move to anaerobic phase?',
                'responses': [
                    'I do 4 weeks of hill training - 2 hill sessions per week, so 8 hill workouts total. Week 1-2: focus on learning technique and form. Week 3-4: push the effort and increase reps. By week 4 my legs feel powerful and I\'m ready for track intervals.',
                    'Lydiard recommended 4-6 weeks depending on fitness level. I do 5 weeks: Week 1-2 moderate effort getting used to hills, Week 3-4 hard effort building power, Week 5 slightly reduced volume as transition to speed. Signs you\'re ready: legs feel springy, able to maintain good form on uphills.',
                    'Quality over duration. Some runners need 3 weeks if they\'re already strong. Others need 6 weeks to develop adequate power. I gauge readiness by: 1) Can I maintain good form for 8-10 hill reps? 2) Do my legs feel powerful? 3) Am I recovering well between sessions? If yes to all, move on.',
                    'I did 4 weeks of hill work and it was perfect. Two sessions weekly: short hill sprints (60-90 sec) and longer hill reps (3-5 min). Keep other days easy. After 4 weeks the strength and power were noticeably improved and I was mentally ready for speed work.',
                ]
            },
        ]

        for thread in threads:
            self._add_thread('lydiard', thread['title'], thread['post'], thread['responses'])
    
    def generate_lydiard_anaerobic_threads(self):
        """Generate anaerobic phase threads"""
        
        threads = [
            {
                'title': 'Transitioning from Lydiard hills to anaerobic phase - what workouts?',
                'post': 'Completed 4 weeks of hill circuits. Moving into anaerobic development phase. What specific workouts should I do? I\'ve read about VO2max intervals, tempo runs, and fartleks but unsure how to structure this phase.',
                'responses': [
                    'Lydiard anaerobic phase is typically 3-4 weeks of VO2max work. I did: Tuesday = 6x800m at 5K pace with 400m jog recovery, Thursday = 4-5x1000m at 10K pace with 90sec recovery, Saturday = 20min tempo at half marathon pace. Maintained easy runs other days plus Sunday long run. This phase sharpened my speed after the strength from hills.',
                    'The anaerobic phase develops your top-end speed and VO2max. My structure over 3 weeks: Week 1: 5x1K at 10K pace, Week 2: 8x800m at 5K pace, Week 3: 6x1K at 10K pace. Two hard workouts per week (Tuesday/Friday), easy runs between, long run Sunday. After 12 weeks base + 4 weeks hills, this phase felt FAST.',
                    'Classic Lydiard anaerobic work: 2 hard sessions per week for 3-4 weeks. I ran Tuesday: track intervals (800s or 1000s at 5K-10K pace), Thursday: tempo run (4-6 miles at half marathon pace), plus easy runs and Sunday long run. Total phase was 4 weeks. My 10K PR dropped 2 minutes after this cycle.',
                    'Key is NOT to overdo volume in anaerobic phase. I did: 6x800m at 5K pace (total 3 miles hard), or 5x1K at 10K pace (total 3.1 miles hard). The workouts are intense but short. Recovery is FULL between reps (2-3 minutes). This develops speed without burning out. Total weekly mileage dropped to 40-45 during this phase.',
                ]
            },
            {
                'title': 'How to pace Lydiard anaerobic intervals correctly?',
                'post': 'Starting VO2max intervals this week after hill phase. How hard should these feel? I\'m supposed to do 8x800m but not sure what pace to target. My 5K PR is 21:30.',
                'responses': [
                    'With a 21:30 5K (6:55/mile pace), your 800m intervals should be around 3:15-3:20 per 800m (6:30-6:40 pace). That\'s roughly 5K pace minus 15-20 seconds per mile. The effort is HARD but controlled - you should be able to complete all reps at consistent pace. If you\'re dying on rep 4, you started too fast.',
                    'Anaerobic intervals are NOT all-out sprints. They\'re controlled hard efforts at 5K race pace or slightly faster. For 800m reps, I target my current 5K pace. With your 21:30 5K, that\'s about 3:18 per 800m (6:36/mile). First rep should feel moderate, middle reps hard, last 2 reps very hard but doable.',
                    'Rule of thumb: 800m reps at current 5K pace, 1000m reps at 10K pace. Your 21:30 5K = 6:55 pace, so aim for 3:15-3:22 per 800m. Use 400m jog recovery (about 2-2.5 minutes). If you can\'t hold pace on the last 2 reps, you went out too fast. These aren\'t max efforts - they\'re threshold training.',
                    'I pace anaerobic intervals by feel: 85-90% effort. First rep should feel like "hard but controlled." Last rep should feel like "very hard but I could do one more if forced." For 800s I target 5K pace. For your 21:30 5K, shoot for 3:18-3:20 per 800m. The recovery jog is crucial - take full 2-3 minutes between reps.',
                ]
            },
            {
                'title': 'Lydiard anaerobic phase for marathoners - is it necessary?',
                'post': 'Training for my first marathon using Lydiard method. I understand base building and hills, but do I really need the anaerobic phase? Marathon pace is so much slower than 5K pace. Seems irrelevant?',
                'responses': [
                    'YES absolutely necessary! The anaerobic phase develops your VO2max which raises your ceiling. Even though marathon is aerobic, improving your VO2max improves ALL paces including marathon pace. After 3 weeks of VO2max work, my marathon pace felt easier. It\'s like upgrading from a 4-cylinder to 6-cylinder engine - cruising speed is more effortless.',
                    'Lydiard himself trained MARATHONERS with speed work. The logic: if you can run 6:00 pace for 1K repeats, then 7:30 marathon pace feels more controlled. I was skeptical too but after adding 3 weeks of 800m intervals following hills, my goal marathon pace went from "hard effort" to "moderate effort." The speed work raised my ceiling.',
                    'It\'s about running economy and efficiency. The anaerobic work teaches your body to run efficiently at faster paces. When you return to marathon pace, your form is smoother, your breathing easier, your leg turnover better. I skipped anaerobic phase my first Lydiard cycle (went straight to coordination/race pace work) and regretted it. Added it the second cycle and ran 12 minutes faster.',
                    'Think of it as sharpening the knife. Base building creates the blade, hills strengthen it, anaerobic phase sharpens it. Even for marathoners, 3-4 weeks of VO2max intervals make marathon pace feel sustainable. My marathon pace is 7:20/mile, but doing 800s at 6:20 pace made that 7:20 feel like jogging.',
                ]
            },
            {
                'title': 'Should I reduce mileage during Lydiard anaerobic phase?',
                'post': 'Finished base at 55 mpw and hills at 50 mpw. Starting anaerobic intervals next week. Do I need to drop total mileage to recover from the hard interval sessions?',
                'responses': [
                    'Yes, slight reduction is normal. I dropped from 52 mpw (hills) to 42-45 mpw during 3-week anaerobic phase. The interval sessions are intense - you need extra recovery. I maintained long run but cut some midweek easy miles. Quality over quantity during this phase.',
                    'Lydiard recommended maintaining volume but being flexible. I kept 48-50 mpw during anaerobic but my easy runs were REALLY easy (9:30-10:00 pace vs normal 9:00). The intervals tax your system - recovery between hard sessions is critical. Don\'t force high mileage if you\'re not recovering.',
                    'I actually increased mileage slightly (48 to 52 mpw) during anaerobic phase but I was very disciplined about easy days. Hard days HARD (intervals at 5K pace), easy days EASY (true conversational). The polarized training worked. But if in doubt, drop 5-10 mpw to ensure recovery.',
                    'The total volume of HARD running is what matters. During anaerobic phase I did 6 miles hard per week (2x 3-mile interval sessions). Compare that to base phase (zero hard miles) - that\'s the added stress. I dropped from 54 to 46 mpw to accommodate. Quality intervals > junk miles.',
                ]
            },
            {
                'subreddit': 'AdvancedRunning',
                'title': 'Lydiard anaerobic phase - track workouts structure?',
                'post': 'Moving into anaerobic/speed phase after hills. What specific workouts did Lydiard recommend? How often? What intensity?',
                'responses': [
                    'Classic Lydiard anaerobic workouts: 1) 6-10x400m at 5K pace with 200m jog, 2) 4-6x800m at 5K pace with 400m jog, 3) 3-4x1200m at 10K pace with 400m jog. Do 2 quality sessions per week for 4 weeks. This develops speed and VO2max after the power from hills.',
                    'I rotate three anaerobic sessions: Tuesday - 8x400m at mile pace (90 sec rest), Thursday - 5x1000m at 5K pace (2 min rest), Saturday - 3-mile tempo at threshold. Each week I progress slightly - more reps or faster pace. This phase is where you feel FAST.',
                    'Lydiard anaerobic development: start with longer intervals (1200m-1600m at 10K pace), progress to shorter faster intervals (400m-800m at 5K-3K pace) over 4 weeks. I do Tuesday track session, Thursday tempo/fartlek, long run Sunday, easy runs other days. The speed comes quickly after hill phase.',
                    'Week 1: 6x800m at 5K pace. Week 2: 8x600m at 5K pace. Week 3: 10x400m at mile pace. Week 4: 5x1K at 5K pace. This progression develops anaerobic capacity systematically. Rest intervals 50-75% of work interval time. The aerobic base makes these workouts feel manageable.',
                ]
            },
            {
                'subreddit': 'AdvancedRunning',
                'title': 'Lydiard speed work - how hard should intervals feel?',
                'post': 'Second week of anaerobic phase. The 400m repeats feel HARD. Should I be dying after each rep or controlled hard? Worried I\'m going too hard or not hard enough.',
                'responses': [
                    'Controlled hard effort. You should finish each interval thinking "I could do one more at this pace." Not all-out sprinting. For 400m repeats at 5K pace, you should be breathing heavy but able to recover within 90-120 seconds. If you\'re completely destroyed after 4 reps, slow down.',
                    'Lydiard intervals are NOT maximal efforts. They\'re specific pace training. 400m at 5K pace should feel comfortably hard - about 8/10 effort. You should be able to complete all prescribed reps at consistent pace. If you\'re slowing significantly on last reps, you started too fast.',
                    'The goal is developing speed at lactate threshold and above, not anaerobic capacity to failure. I target: 400m at current 5K pace, 800m at 10K pace, 1200m at half marathon pace. Should feel hard but sustainable for all reps. If form breaks down, ease off the pace.',
                    'Use heart rate as guide: intervals should get you to 90-95% max HR. After rest interval, HR should drop to 65-70% before starting next rep. This ensures adequate recovery between reps and trains speed without overtraining. Pace should feel hard but controlled.',
                ]
            },
            {
                'subreddit': 'AdvancedRunning',
                'title': 'Combining Lydiard anaerobic work with marathon training?',
                'post': 'Training for marathon using Lydiard. The anaerobic phase seems focused on 5K-10K speed. How does this translate to marathon performance?',
                'responses': [
                    'The speed work improves running economy and raises lactate threshold - both critical for marathon. My marathon pace got easier after anaerobic phase because I developed faster leg turnover and more efficient stride. Trust the process - the speed work DOES help marathon performance.',
                    'Lydiard proved this with his athletes - the speed development improves all distances. After 4 weeks of 400m-1200m intervals, my marathon pace felt like easy running. The increased VO2max and economy translate directly to faster sustainable pace at marathon distance.',
                    'Think of it as raising your ceiling. If your 5K pace improves from 7:00 to 6:45 per mile through speed work, your marathon pace naturally improves too. The anaerobic phase develops top-end speed that makes marathon pace relatively easier. I dropped 8 minutes off my marathon time.',
                    'The anaerobic work develops fast-twitch fibers and improves neuromuscular coordination. This means at marathon pace your muscles are working at lower percentage of maximum, so they can sustain effort longer. It\'s counter-intuitive but the speed work is essential for marathon success.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread('lydiard', thread['title'], thread['post'], thread['responses'])
    
    def generate_lydiard_coordination_threads(self):
        """Generate coordination phase threads"""
        
        threads = [
            {
                'title': 'Lydiard coordination phase - what does race pace training look like?',
                'post': 'Finished base, hills, and anaerobic phases. Now in the 3-week coordination phase before my marathon. What workouts should I do to dial in race pace?',
                'responses': [
                    'Coordination phase is about getting COMFORTABLE at goal marathon pace. I did: Tuesday = 8 miles with middle 4 at marathon pace, Thursday = 6x1 mile at marathon pace with 90sec recovery, Saturday = 10-12 mile progression run finishing at marathon pace. This taught my body what race pace feels like when moderately tired.',
                    'The coordination workouts bridge speed work and race execution. My structure over 3 weeks: Week 1: 3x2 miles at marathon pace (2min rest), Week 2: 4x2 miles at marathon pace (90sec rest), Week 3: 2x3 miles at marathon pace (2min rest). These felt EASY after the VO2max work. That\'s the point - marathon pace should feel controlled now.',
                    'I used tempo runs at marathon pace during coordination. Tuesday: 8 miles at marathon pace steady, Thursday: 5x1 mile at marathon pace with 1min jog recovery, Sunday: 16-18 mile long run with last 6 miles at marathon pace. This phase is about ingraining the FEEL of race pace into your muscle memory.',
                    'Lydiard prescribed "strong" runs at marathon pace or slightly faster. I did 10-12 mile runs at goal marathon pace (7:30/mile) twice per week. After all the base building, hills, and speed work, these felt smooth and sustainable. The coordination phase builds confidence that you CAN hold race pace for 26.2 miles.',
                ]
            },
            {
                'title': 'How hard should coordination phase runs feel after Lydiard anaerobic work?',
                'post': 'Just finished 3 weeks of hard VO2max intervals. Starting coordination phase this week. How should marathon pace feel now? Should it seem easy?',
                'responses': [
                    'Marathon pace should feel MODERATE to COMFORTABLE after anaerobic phase. My goal MP was 7:45/mile. After doing 800s at 6:20 pace for 3 weeks, that 7:45 felt like cruise control. If marathon pace still feels hard in coordination phase, your goal pace might be too aggressive. Adjust accordingly.',
                    'This is where Lydiard system proves itself. After 12 weeks base + 4 weeks hills + 3 weeks speed, your marathon pace should feel easier than it did at the start of training. I ran 8-mile tempo at marathon pace and it felt like a moderate effort, not a hard workout. That\'s the fitness progression working.',
                    'Marathon pace in coordination phase should be sustainable and controlled. I did 6x1 mile at MP with 1 minute rest and each rep felt steady - breathing controlled, legs fresh, no strain. Compare that to early in training when MP felt like a PUSH. The phases build on each other perfectly.',
                    'If MP feels EASY, you might be ready for a faster goal pace. I started training targeting 3:30 (8:00/mile) but after speed phase, 8:00 felt too slow. Bumped coordination work to 7:50 pace and that felt "comfortably hard" - the right effort. Ended up running 3:25 on race day.',
                ]
            },
            {
                'title': 'Coordination phase mileage - maintain, increase, or decrease?',
                'post': 'Hit 44 mpw during anaerobic phase. Now starting 3-week coordination before marathon. Should I build mileage back up, maintain 44, or taper slightly?',
                'responses': [
                    'I built back up slightly during coordination. Went from 44 mpw (anaerobic) to 48-50 mpw (coordination). The marathon pace workouts feel controlled after speed work, so you can handle more volume. My weekly structure: 2 MP workouts, 4 easy runs, 1 long run = 48-52 miles comfortably.',
                    'Maintain or slight increase is fine. I held steady at 46 mpw throughout coordination phase. Didn\'t want to add too much volume right before taper. The quality marathon pace work was enough stimulus. Better to feel fresh entering taper than to push mileage aggressively.',
                    'Lydiard recommended building volume slightly in coordination phase since intensity is lower than anaerobic intervals. I went from 42 to 48 mpw. Added miles to easy runs and extended long run from 16 to 18 miles. The extra aerobic work complemented the marathon pace sessions nicely.',
                    'Consider your race timeline. If marathon is 5+ weeks away, build volume slightly (add 5-10 mpw). If race is 3 weeks away, maintain current mileage. I had 4 weeks from start of coordination to race, so I held 45 mpw through coordination then began taper.',
                ]
            },
            {
                'subreddit': 'AdvancedRunning',
                'title': 'Lydiard coordination phase - what exactly is it?',
                'post': 'Finishing anaerobic phase, moving to "coordination" or "sharpening" phase. What workouts? How is this different from anaerobic work? Goal is marathon in 4 weeks.',
                'responses': [
                    'Coordination phase is about race-specific sharpening. For marathon: 1-2x per week do tempo runs at marathon pace (8-12 miles), or long intervals (3-4x2 miles at half marathon pace). Volume reduces, intensity is specific to goal race. This phase teaches your body the exact rhythm needed for race day.',
                    'I do 2-week coordination phase before marathon: Week 1 - 10 miles at marathon pace Tuesday, 5x1-mile at half marathon pace Friday. Week 2 - 8 miles at marathon pace Tuesday, 3x2K at 10K pace Friday. Then taper. This fine-tunes pace judgment and race-specific fitness.',
                    'Coordination is about bringing together aerobic base, power from hills, and speed from anaerobic phase into RACE PACE. Workouts become longer and more specific. Instead of 400m repeats, do mile repeats at goal pace. Instead of hill sprints, do sustained tempo at race pace. Mileage drops but quality increases.',
                    'Think of coordination as rehearsal for race. I do: 1) Long runs with marathon pace segments (16 miles with middle 10 at MP), 2) Race-pace intervals (6x1-mile at MP), 3) Sustained tempos at MP. This phase is when everything clicks - the speed, endurance, and pace judgment come together.',
                ]
            },
            {
                'subreddit': 'AdvancedRunning',
                'title': 'How long should Lydiard coordination phase be?',
                'post': 'Sources vary on coordination phase length - I\'ve seen 2-4 weeks. What worked for you before marathon? When do you start tapering?',
                'responses': [
                    'I do 3-week coordination then 2-week taper. Week 1: long tempo at MP. Week 2: MP intervals. Week 3: race pace dress rehearsal (12-14 miles with middle 8-10 at MP). Then two weeks of reduced volume with one short speed session to maintain sharpness.',
                    'Coordination phase should be 2-3 weeks for marathon. Longer risks overtraining, shorter doesn\'t allow adequate race-specific adaptation. I do 3 weeks with 2 quality sessions weekly, then taper. The key is practicing goal pace without accumulating fatigue.',
                    'Two weeks is enough if your base and speed phases were solid. I do: Week 1 - two MP tempo runs (8 miles and 10 miles). Week 2 - one MP run (6 miles) and one faster interval session. Then 10-day taper. Keep it simple and focused on race pace.',
                    'Three weeks coordination for marathon: reduce weekly mileage by 10-15% but maintain quality sessions. Focus is goal pace - everything at or near marathon pace. By end of coordination phase, MP should feel comfortable and controlled. Then taper properly.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread('lydiard', thread['title'], thread['post'], thread['responses'])
    
    def generate_lydiard_taper_threads(self):
        """Generate taper threads"""
        
        threads = [
            {
                'title': 'Lydiard taper approach - how to reduce mileage before marathon?',
                'post': 'Two weeks out from marathon. Peaked at 55 mpw during coordination phase. How should I taper using Lydiard principles? Some plans drop 50%, others only 25%.',
                'responses': [
                    'Lydiard taper is GRADUAL, not drastic. I went: Peak week 55 miles → 2 weeks out 45 miles → 1 week out 30 miles → Race week 15 miles. The reduction is smooth, not a cliff. Key: maintain some quality - I still did 2 miles at marathon pace 3 days before race to stay sharp.',
                    'The Lydiard taper maintains intensity but reduces volume. My last 3 weeks: 52 miles with MP workout → 40 miles with short tempo → 25 miles all easy. I did NOT eliminate hard running completely - kept a few strides and short race-pace segments to avoid feeling flat on race day.',
                    'Classic Lydiard: reduce volume 20-30% each of the last 2 weeks, keep some sharpening work. I dropped from 50 to 38 miles (2 weeks out) to 22 miles (race week). Tuesday of race week I ran 6 miles with 2 miles at marathon pace. Thursday did 4 easy with 6x100m strides. Felt sharp on Sunday.',
                    'Don\'t taper too hard! Lydiard believed in staying active. My race week: Monday 6 miles easy, Tuesday 5 miles with 8x20sec strides, Wednesday 4 miles easy, Thursday 3 miles easy, Friday rest, Saturday 2 miles easy + 4x100m strides, Sunday RACE. Total 20 miles race week. Legs felt fresh but not sluggish.',
                ]
            },
            {
                'title': 'Should I do any fast running during Lydiard taper week?',
                'post': 'Race week is here. Some sources say run all easy, others say do strides or short race pace segments. What does Lydiard prescribe?',
                'responses': [
                    'Lydiard included STRIDES during taper week to maintain leg turnover and neuromuscular sharpness. I did strides Tuesday and Thursday of race week: 6x100m at near-sprint pace after easy runs. This kept my legs feeling springy without adding fatigue. Race day my legs felt alive, not sluggish.',
                    'Absolutely do short fast segments in taper week. I ran 4 miles easy Tuesday with 2 miles at marathon pace embedded. Thursday did 3 miles easy with 8x20 second strides. The touch of speed maintains feel and confidence without accumulating fatigue. Completely easy taper left me feeling flat in previous races.',
                    'Lydiard believed in staying "sharp" not "flat." Race week I did: Monday 6 easy, Tuesday 5 easy + 1 mile at MP + 1 mile easy, Wednesday 4 easy, Thursday 3 easy + 6x15sec strides, Friday rest, Saturday 2 easy. The little touches of pace kept my body remembering what it needs to do on Sunday.',
                    'Balance freshness with sharpness. My race week included ONE workout Tuesday: 4 miles with middle 2 at marathon pace. That\'s it for structured work. Thursday I added 5x100m strides after easy 3 miles. Everything else was pure easy running. Felt perfect on race day - fresh legs but dialed in.',
                ]
            },
            {
                'title': 'Taper anxiety - feeling sluggish during Lydiard taper, normal?',
                'post': 'One week out from marathon. Following Lydiard taper protocol (reduced mileage, added rest). My easy runs feel sluggish and slow. Worried I\'m losing fitness. Is this normal?',
                'responses': [
                    'Completely normal! Taper sluggishness is real. Your body is absorbing months of training. Easy runs feel slow because you\'re running them at TRUE easy pace for first time in weeks - no residual fatigue masking it. On race day, the taper magic kicks in. Trust the process.',
                    'I feel sluggish EVERY taper. Legs feel heavy, pace feels slow, I panic. Then race day hits and I feel like a new person. The taper is WORKING - your body is supercompensating. Those "heavy legs" are actually your muscles repairing and storing glycogen. You\'ll feel the payoff on race morning.',
                    'The sluggishness is partly psychological. You\'re running fewer miles and lower intensity, so there\'s no adrenaline or training stimulus. It FEELS wrong. But your body is rebuilding. I did 3-day taper test: ran 2 miles at marathon pace 4 days out. Felt terrible, slow, heavy. Race day ran 26.2 at same pace feeling strong. Taper works.',
                    'Add some strides if you feel sluggish - they\'ll help. I was feeling dead-legged Thursday before Sunday marathon. Did 6x100m strides at 5K pace. Immediately felt snappier. The strides wake up your nervous system without adding fatigue. Two days later on race day, legs felt perfect.',
                ]
            },
            {
                'subreddit': 'AdvancedRunning',
                'title': 'Lydiard taper - how much to reduce mileage?',
                'post': 'Marathon in 10 days. Been running 60 mpw during training. How drastically should I cut volume during taper? Nervous about losing fitness vs arriving fresh.',
                'responses': [
                    'Lydiard taper: reduce volume by 40-50% but maintain some intensity. I went from 60 mpw to 35-40 mpw in final 10 days. Include 2-3 short sessions with marathon pace efforts to stay sharp. You won\'t lose fitness in 10 days but you WILL recover from training fatigue. Trust the taper.',
                    'Classic Lydiard taper is 10-14 days. Week before race: 50% of peak mileage. Include one session of 6-8x400m at race pace (not faster) to maintain leg speed. Last 3 days: very easy short runs. I went from 65 mpw to 32 mpw and felt perfect on race day.',
                    'Two-week taper protocol: Week 1 (14-8 days out) reduce to 60% volume, keep long run at 10-12 miles with MP sections. Week 2 (7-1 days out) reduce to 40% volume, one short speed session (4-6x200m at race pace), rest is easy running. Race day you feel explosive.',
                    'Don\'t fear losing fitness - it takes 2-3 weeks of no running to detrain significantly. I cut from 70 mpw to 30 mpw in final two weeks. Included some strides and short race-pace segments but otherwise ran easy. Legs felt fresh and powerful on race day. The taper works.',
                ]
            },
            {
                'subreddit': 'AdvancedRunning',
                'title': 'Taper crazies - feeling sluggish before marathon',
                'post': 'One week from marathon and I feel slow and heavy. Every run feels like trudging through mud. Is this normal during taper? Starting to panic.',
                'responses': [
                    'Completely normal - welcome to "taper crazies." Your body is supercompensating. The sluggish feeling is your legs absorbing all that training and rebuilding stronger. I feel terrible during taper week but always feel amazing on race day. Trust the process and keep runs easy.',
                    'The heavy legs are GOOD - it means glycogen is being stored with water in muscles. You\'ll feel heavy and bloated during taper but on race day when you start running at pace, you\'ll feel light and powerful. Every marathon I feel awful in taper, perfect on race day.',
                    'Stop doing workout-pace efforts in final week. Only easy running and maybe 4-6 short strides to maintain leg turnover. The sluggish feeling is normal - you\'re well-rested but not yet race-primed. That happens when the gun goes off and adrenaline kicks in.',
                    'I felt terrible my entire taper week before running 2:52 marathon. The rested legs feel weird and heavy because you\'re not fatigued anymore. On race morning your body will be ready. Just keep runs EASY, stay off your feet when not running, and trust your training.',
                ]
            },
        ]

        for thread in threads:
            self._add_thread('lydiard', thread['title'], thread['post'], thread['responses'])
    
    def generate_5k_training_threads(self):
        """Generate comprehensive 5K training threads"""
        
        threads = [
            {
                'subreddit': 'running',
                'title': 'First 5K race in 8 weeks - realistic time goal?',
                'post': 'Signed up for my first 5K. I can currently run 2 miles at 10:30/mile pace. What\'s a realistic goal time for race day if I train consistently?',
                'responses': [
                    'For your first 5K focus on FINISHING over time. That said, if you can run 2 miles at 10:30 now, aiming for 32-34 minutes (10:00-11:00 pace) is realistic with 8 weeks training. Build up to running 3.5-4 miles continuously in training and you\'ll be ready.',
                    'With 8 weeks you can definitely improve. I went from 11:00/mile training pace to racing my first 5K at 9:45 pace. The key was doing one speed workout per week - either 6x400m at goal pace or a 2-mile tempo run. You have time to see real gains.',
                    'Don\'t just run easy miles. Add some faster running: try 4x800m at slightly faster than goal pace once a week. If targeting 10:00/mile race pace, do those 800s at 9:30-9:45 pace with 2-min recovery. I dropped from 32min to 28min in my first 5K season doing this.',
                    'Build your base first. Week 1-4: just run 3-4x per week building to 12-15 miles total. Week 5-7: add one speed session per week. Week 8: taper. Don\'t overthink it - consistency matters more than fancy workouts for first 5K.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'How often should I run per week for 5K training?',
                'post': 'Training for my first 5K in 10 weeks. Currently not running at all. Should I run 3, 4, or 5 days per week? What\'s optimal for beginners?',
                'responses': [
                    'Start with 3 days per week for first month, then build to 4-5 if feeling good. I did Mon/Wed/Fri for 4 weeks, then added Saturday. This gave my body adaptation time while building consistency. By race day I was running 5x per week comfortably.',
                    'Three days is perfect for beginners. Gives you rest days to recover and reduces injury risk. I ran Tues/Thurs/Sat for my first 5K training cycle. One run was a bit longer (30-40 min), two were shorter (20-25 min). That structure worked great.',
                    'Quality over quantity. Three well-executed runs beat five crappy ones. I did 3x per week: one long slow run (40 min), one tempo run (25 min with 15 min at comfortably hard pace), one easy run (30 min). Simple but effective.',
                    'Four days per week is sweet spot for 5K training. I did Mon/Wed/Fri/Sun. Monday easy, Wednesday speed work (intervals or tempo), Friday easy, Sunday longer run. Two days off per week kept me fresh and injury-free.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'What pace should I run my training runs for 5K?',
                'post': 'Training for 5K race with goal time of 27 minutes (about 8:40/mile). What pace should my easy runs be? Should they all be at race pace?',
                'responses': [
                    'Easy runs should be 1-2 min/mile SLOWER than race pace. With 8:40 goal pace, your easy runs should be 9:40-10:40/mile. I know it feels slow, but easy pace builds aerobic base without accumulating fatigue. Save race pace for one workout per week.',
                    'Most training should be EASY. I trained for sub-27 5K and my easy runs were 10:00-10:30 pace. Only one day per week did I hit race pace or faster (tempo runs or intervals). The easy miles build your engine, the hard miles sharpen your speed.',
                    '80/20 rule: 80% of your miles easy, 20% hard. For 5K training with 27min goal, run easy at 10:00-11:00 pace most days. One day per week do speed work: either tempo run at 8:40 pace for 15-20 minutes, or 6x800m at 8:20 pace with recovery.',
                    'Your easy pace should be conversational - you can speak full sentences comfortably. For me training for 26min 5K (8:22 pace), my easy runs were 9:45-10:15. Felt ridiculously slow but that\'s the point. Built endurance without burning out.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Best speed workout for 5K improvement?',
                'post': 'Been running 5Ks in the 28-29 minute range. Want to break 27 minutes. What speed workout will give me the biggest improvement?',
                'responses': [
                    'Tempo runs at 5K pace are gold for breaking through plateaus. Run 20-25 minutes at goal 5K pace (or slightly faster) with warm-up and cool-down. I did this once per week and dropped from 28:15 to 26:45 in 8 weeks. The sustained pace teaches your body race effort.',
                    '800m intervals at current 5K pace or slightly faster. Do 6-8x800m with 400m jog recovery. For 27min goal that\'s 4:20 per 800m (8:40 pace). These hurt but they work. I did them Tuesday evenings, easy runs other days, and saw massive gains in VO2max.',
                    'Mix it up between tempo runs and intervals. Week 1: tempo run (25min at goal pace), Week 2: 8x400m at faster than race pace, Week 3: 6x800m at race pace. The variety prevents adaptation and works different energy systems. Dropped from 29min to 26:30 using this approach.',
                    'Fartlek runs helped me most. Warm up 10 min, then do 8-10 x 2min hard / 2min easy. The hard portions should be at 5K pace or faster. This builds speed endurance without the pressure of hitting exact splits on a track. More fun and equally effective.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Shin splints ruining my 5K training - how to prevent?',
                'post': 'Three weeks into 5K training and I\'m getting shin pain. Running 4 days per week, about 15 miles total. How do I prevent shin splints from getting worse?',
                'responses': [
                    'Classic case of too much too soon. Take 5-7 days complete rest, then restart running every other day. When I got shin splints I took a full week off, then started back with run/walk intervals. Built back gradually - no pain since then.',
                    'Strengthen your shins: do toe raises daily (stand on heels, lift toes up toward shin, hold 2 seconds, repeat 20x). Also check your shoes - if they\'re old or not right for your foot type, that can cause shin splints. I replaced worn shoes and shin pain vanished.',
                    'Reduce your mileage by 30-40% immediately. If running 15 miles, drop to 10 miles spread over 3 days instead of 4. Give your body adaptation time. I cut volume for 2 weeks, added shin strengthening exercises, slowly built back up. Problem solved.',
                    'Surface matters. Running on concrete is brutal on shins. Switch to asphalt, track, or trails if possible. I got shin splints running on sidewalks, switched to park paths (softer surface) and pain disappeared within a week. Also added calf stretching after every run.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Couch to 5K vs custom training plan?',
                'post': 'Complete beginner wanting to run a 5K. Should I follow Couch to 5K program or create my own plan? What are pros/cons?',
                'responses': [
                    'Couch to 5K is PERFECT for absolute beginners. It\'s structured, gradual, and proven. The run/walk intervals build fitness safely. I started with C25K and it got me from zero to 5K in 9 weeks without injury. Follow the program - it works.',
                    'C25K pros: structured, progressive, reduces injury risk. Cons: can feel slow for some people, rigid schedule. I did C25K for first 6 weeks then customized last 3 weeks. The foundation from C25K was essential - don\'t skip the gradual buildup.',
                    'Start with C25K if you\'re truly a beginner (haven\'t run in years). If you have some fitness base, you might find it too conservative. I could already jog 15 minutes so I started at Week 4 of C25K and progressed from there. Know your starting point.',
                    'The beauty of C25K is it prevents you from doing too much too soon. Most beginner injuries come from enthusiasm + poor planning. C25K gives you a smart progression. Once you complete the program, then you can start customizing. Foundation first, creativity later.',
                ]
            },
            {
                'subreddit': 'running',
                'title': '5K race day pacing strategy?',
                'post': 'First 5K race this weekend. Goal is 27 minutes (8:40 pace). Should I start conservatively or go out hard? What pacing strategy works best?',
                'responses': [
                    'Start slightly conservative, finish strong. Go out at 8:45 pace for mile 1, then 8:40 for mile 2, then 8:30-8:35 for mile 3 if feeling good. Negative splitting (second half faster) is safer than blowing up. I ran even splits my first 5K and had nothing left for finish.',
                    'First 5K just go for even pacing. Hit 8:40 pace from start to finish. Don\'t get sucked into going out at 8:00 pace because of race adrenaline - you\'ll pay for it in mile 3. I went out too fast (8:20 for mile 1) and died horribly, barely held 9:15 pace final mile.',
                    'The 5K is short enough that you can afford to be slightly aggressive. I went out at goal pace minus 5 seconds (8:35 for 8:40 goal) and held it. Had enough in tank to pick it up last 800m. But don\'t go crazy - 8:20 pace would be too fast for 8:40 goal.',
                    'Practice race pace in training so you KNOW what 8:40 feels like. Then on race day, trust that feel. Don\'t look at watch first mile - just run by effort. Check after mile 1 to see if you\'re on pace. I obsessed over my watch during first 5K and psyched myself out.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Should I taper for a 5K race?',
                'post': 'First 5K race in one week. Should I reduce mileage this week or train normally? What does 5K taper look like?',
                'responses': [
                    'Light taper for 5K. The week before race: Monday easy 3 miles, Tuesday easy 3 miles with 4x20sec strides, Wednesday easy 2 miles, Thursday complete rest, Friday easy 2 miles with 4 strides, Saturday rest, Sunday RACE. Reduced volume but maintained some sharpness.',
                    'For 5K you don\'t need a dramatic taper like marathon. Just reduce volume 30-40% and keep one workout. I did my normal easy runs race week but cut distances in half. Tuesday did 6x400m at race pace (shortened from usual 8 reps). Felt fresh but not flat on race day.',
                    'Mini-taper is plenty. Cut your longest run from say 5 miles to 3 miles. Drop total weekly volume from 15 miles to 10 miles. Do some strides mid-week to stay sharp. Take 2 rest days before race instead of usual 1 day. That\'s it.',
                    'Don\'t overthink 5K taper. Just run easy the week before and take day before race completely off. I made mistake of doing hard workout 3 days before my first 5K - legs were still tired on race day. Easy all week = fresh legs Sunday.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'First 5K training plan - complete beginner',
                'post': 'Never run before. Signed up for 5K in 10 weeks. What training plan should I follow? How many days per week? Any tips for someone starting from zero?',
                'responses': [
                    'Couch to 5K (C25K) is perfect for beginners. 3 runs per week, starts with run/walk intervals, gradually builds to continuous running. Takes 8-9 weeks. I went from unable to run 60 seconds to finishing 5K using this program. Download the C25K app - it guides you through every workout.',
                    'Start conservatively. Week 1-2: walk/jog intervals (1 min jog, 2 min walk) for 20-30 minutes, 3x per week. Week 3-4: increase jog intervals to 2 minutes. Week 5-6: 5 min jog, 2 min walk. Build gradually. The key is CONSISTENCY not speed. Walking breaks are fine.',
                    'Three days per week is ideal for beginners: Monday/Wednesday/Saturday. This gives rest days between runs. Start with 20 minutes of run/walk, build to 30 minutes continuous jogging over 8 weeks. Don\'t worry about pace - just focus on time on feet. Speed comes later.',
                    'Get properly fitted running shoes first - go to running store. Then follow C25K or similar walk-to-run program. The biggest mistake beginners make is running too fast too soon and getting injured. Keep it EASY, almost embarrassingly slow. You should be able to talk while running.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'How to break 30 minutes in 5K?',
                'post': 'Currently running 5K in 33-34 minutes. Goal is sub-30. What training should I add? More miles? Speed work? Currently running 3x per week, about 12 miles total.',
                'responses': [
                    'To break 30 minutes you need both more mileage AND speed work. Build to 20-25 mpw over 8 weeks. Add 4th run per week. Once at 20+ mpw, add weekly speed session: 6-8x400m at 6:00 pace (your goal 5K pace) with 90 sec rest. Keep other runs easy.',
                    'I broke 30 by increasing weekly mileage from 12 to 22 mpw. Ran 4 days per week: easy 4-miler, easy 5-miler, speed workout (5K pace intervals), long run 8 miles. The increased aerobic base made the biggest difference. Speed work was: 5x1K at goal pace or 8x400m.',
                    'Weekly speed session is key: Tuesday do 6x800m at 5:50-6:00 pace (2 min rest). Thursday easy 5 miles. Saturday tempo run (2 miles easy, 15 min at 6:20 pace, 1 mile easy). Sunday long run 7-8 miles. Total 20 mpw. Broke 30 after 10 weeks of this structure.',
                    'Focus on consistency first. Build base mileage to 20+ mpw running 4-5x per week. Once base is solid, add ONE speed session weekly. I did: 1 long run (7-8 miles easy), 1 tempo run (20 min at 6:30 pace), 1 interval session (6x600m at 5:45 pace), 2 easy runs. Sub-30 came naturally.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Racing 5K - pacing strategy?',
                'post': '5K race next week. Should I go out fast and try to hang on? Start conservative? Even pace? Never raced 5K before, goal is 28 minutes.',
                'responses': [
                    'Even pacing is safest for first 5K race. Run first mile at goal pace (9:00), mile 2 at goal pace, then push final mile/kick. Going out too fast (8:30 first mile) will destroy you - the pain in final mile isn\'t worth 10-second gain. Practice goal pace in training so it feels comfortable.',
                    'Slight negative split works well: First mile 9:10, mile 2 at 9:00, final 1.1 at 8:45 effort. You want to finish feeling like you gave everything but not like you died at mile 2. The 5K hurts regardless - better to hurt while speeding up than while drastically slowing down.',
                    'My 5K strategy: first 800m controlled (not racing others), settle into goal pace by mile 1, hold steady through mile 2, empty the tank final half mile. The race should feel: mile 1 "this is manageable", mile 2 "this is getting hard", mile 3 "I\'m suffering but pushing." Don\'t go out too fast.',
                    'Use the first kilometer to get into rhythm. Don\'t get caught up in start line chaos. Find goal pace by 1K mark, maintain through 3K, then progressively push from 3K to finish. Practice surging at end of tempo runs so you know how to kick when tired. Even pacing with strong finish is ideal.',
                ]
            },
            {
                'subreddit': 'running',
                'title': '5K specific workouts - what actually works?',
                'post': 'Training for competitive 5K (targeting 19-20 minutes). What specific workouts prepare you best for 5K racing? Currently doing random intervals without clear purpose.',
                'responses': [
                    'Core 5K workouts: 1) 5-6x1K at 5K pace (90 sec rest) - teaches goal pace, 2) 10-12x400m at mile pace (60-75 sec rest) - builds speed, 3) 2-3x2K at tempo pace (2 min rest) - builds stamina. Rotate these weekly. Do one speed session per week, rest days are easy mileage.',
                    'My 5K training: Tuesday - intervals (8x600m at 5K pace, 90 sec jog), Friday - tempo (3 miles at 10K pace), Sunday - long run 10-12 miles easy. Weekly mileage 35-40. The combination of pace-specific work and aerobic base got me from 21 to 19 minutes in 12 weeks.',
                    'Threshold work is underrated for 5K. I do: 1) Weekly tempo - 20 minutes at lactate threshold (slightly slower than 5K pace), 2) Weekly intervals - 6x800m at 5K pace, 3) Long run with progressive finish - 8 miles with final 2 at tempo. Plus easy runs. This balanced approach works.',
                    'VO2max intervals are essential: 5x1000m at 5K pace with 2 min rest. Do this weekly. Also add: cruise intervals (4x1-mile at tempo pace), and short speed (10x200m at mile pace). Mix in 8-10 mile long run weekly. Base mileage of 30-35 mpw minimum for competitive 5K.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)
    
    def generate_10k_training_threads(self):
        """Generate comprehensive 10K training threads"""
        
        threads = [
            {
                'subreddit': 'running',
                'title': 'Stepping up from 5K to 10K - what changes in training?',
                'post': 'Ran several 5Ks, best time 24:30. Want to train for 10K. How should training change? Just run longer or need different workouts?',
                'responses': [
                    'Main difference: longer long run and slightly higher weekly mileage. For 5K I peaked at 25 mpw. For 10K I built to 35 mpw. Long run went from 6 miles to 8-9 miles. Keep one speed workout per week but slightly longer intervals (1000m instead of 800m).',
                    '10K training is more aerobically focused than 5K. I added a weekly tempo run (3-4 miles at 10K pace) and kept doing intervals but made them longer (6x1K instead of 8x800m). Long run extended from 60 to 75 minutes.',
                    'The jump from 5K to 10K is significant - you\'re doubling the distance. Build mileage gradually. I went from 22 mpw (5K training) to 32 mpw (10K) over 8 weeks. Added miles to easy runs and extended long run. One speed session per week stayed the same.',
                    'Threshold work becomes more important for 10K. I did tempo runs at 10K pace (25-30 minutes) once per week. This taught my body to sustain faster pace longer. Intervals stayed similar to 5K training but with slightly longer reps.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'How long should my long run be for 10K training?',
                'post': 'Training for first 10K (6.2 miles). How long should my weekly long run be? Is 8 miles enough or should I go longer?',
                'responses': [
                    'For 10K training, long run should be 8-10 miles. I built mine to 9 miles during peak training. The long run develops aerobic endurance and teaches your body to handle fatigue. Going beyond 10 miles isn\'t necessary for 10K - you\'re not training for marathon.',
                    '8 miles is perfect. That\'s about 75-90 minutes of running for most people at easy pace. I peaked at 8.5 miles for my long run when training for 10K. More important than distance is EFFORT - keep long runs conversational pace, not a race effort.',
                    'I did 10-mile long runs for 10K training but probably overkill. 8 miles is plenty. Focus on maintaining easy pace throughout. The long run builds your aerobic base - it\'s not a test of how far you can run or how fast.',
                    'Build long run gradually: start at 5-6 miles, add 0.5-1 mile per week, cap at 8-10 miles. I went 5-6-6-7-7-8-8-9-9 miles over 9 weeks. This progression kept me injury-free while building endurance for race day.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Best tempo run structure for 10K?',
                'post': 'Want to add tempo runs to my 10K training. How long should they be and what pace? Currently running around 52 minutes for 10K.',
                'responses': [
                    'With 52min 10K (8:23 pace), do tempo runs at 8:30-8:40 pace for 20-30 minutes. Warm up 10min, tempo 25min, cool down 10min. I did this weekly and dropped my 10K from 53min to 49min in 10 weeks. Tempo runs build lactate threshold which is critical for 10K.',
                    'Start with 20-minute tempo runs at 10K pace, build to 30 minutes over 6-8 weeks. For your 52min 10K, that\'s 8:23 pace sustained. Add 2-mile warm-up and 1-mile cool-down. This workout teaches your body to sustain race pace when fatigued.',
                    'I did progressive tempo runs: 3 miles starting at easy pace, getting faster each mile, ending at 10K pace. Example: mile 1 at 9:00, mile 2 at 8:40, mile 3 at 8:20. This builds both endurance and speed. Helped me PR by 2 minutes.',
                    'Tempo runs should feel "comfortably hard" - you can speak short phrases but not hold a conversation. For 52min 10K runner, I\'d do 4 miles at 8:30-8:40 pace once per week. That\'s slightly slower than race pace but sustained for longer duration.',
                ]
            },
            {
                'subreddit': 'running',
                'title': '10K race nutrition - do I need gels?',
                'post': 'First 10K race next month. Do I need to bring gels or energy chews? Race will take me about 50 minutes. Is water enough?',
                'responses': [
                    'For 50-minute 10K, water is enough. Your body has plenty of glycogen for that duration. I\'ve run 20+ 10Ks and never taken gel or food during race. Just grab water at aid stations if available. Save the fueling strategy for half marathon and longer.',
                    'No gels needed for 10K unless you\'re out there for 70+ minutes. Your glycogen stores can easily handle 50 minutes. Just eat a normal breakfast 2-3 hours before race (toast, banana, coffee). Sip water if offered but even that\'s optional for 50min effort.',
                    'I tried taking a gel at mile 4 of my first 10K "just in case" and it was a mistake. Upset my stomach and didn\'t provide any benefit. For 10K distances just hydrate normally before race and you\'re fine. Simple breakfast, water, and go race.',
                    '10K is short enough to run fasted if you prefer. I do morning 10K races with just coffee beforehand - no food. Definitely no mid-race fueling needed. If race is afternoon, have a light meal 3 hours prior. Water at aid stations is plenty.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'How to pace a 10K race for best time?',
                'post': 'Running first 10K next week, goal is sub-50 minutes. Should I go out conservative or push the pace early? What pacing strategy works best?',
                'responses': [
                    'Even pacing is best for 10K. Target 8:02-8:03 per mile throughout. Going out 10 seconds too fast will catch up to you by mile 5. I went out at 7:45 pace trying for sub-48, blew up at mile 5, finished in 50:15. Second attempt I ran even 7:55s and got 49:10.',
                    'Slightly negative split strategy: miles 1-3 at 8:05 pace, miles 4-5 at 8:00, last 1.2 miles at 7:50-7:55 pace if feeling good. This conservative start saves your legs for a strong finish. Most 10K PRs come from disciplined pacing, not heroic early efforts.',
                    'The 10K hurts no matter how you pace it, but even pacing hurts least. I target exact goal pace (8:03 for sub-50) from mile 1. Don\'t start faster hoping to bank time - doesn\'t work. Your body will make you pay in miles 4-6 if you go out too hard.',
                    'First 5K should feel controlled/comfortable, second 5K should feel hard/very hard. I aim for dead even splits: 24:45 first 5K, 24:45 second 5K for 49:30 finish. Checking my split at 5K mark tells me if I\'m on pace or need to adjust.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Ideal weekly mileage for 10K training?',
                'post': 'How many miles per week should I run when training for a 10K? Currently doing 20 mpw comfortably. Is that enough or do I need more?',
                'responses': [
                    'For competitive 10K times (sub-45), aim for 35-45 mpw. For finishing comfortably (50-60 min), 25-30 mpw is plenty. I trained at 32 mpw and ran 48:30. The key is quality over quantity - one speed workout per week matters more than junk miles.',
                    '20 mpw is a good starting point. Build to 28-32 mpw over 8-10 weeks. That gives you room for longer long run (8-9 miles), one speed workout (5-6 miles including warm-up/cool-down), and 3-4 easy runs. Don\'t jump straight to 40 mpw - injury risk is high.',
                    'I trained for my first 10K at 25 mpw and ran 52 minutes. Trained for second 10K at 35 mpw and ran 47 minutes. The extra mileage absolutely helped - more aerobic development, better endurance. But build gradually, 10% per week max.',
                    'It depends on your goals. Sub-50 minute 10K: 30+ mpw. Sub-45 minute: 40+ mpw. Sub-40 minute: 50+ mpw. But these are general guidelines. Some runners do more with less mileage through smart training. Quality workouts + consistency + recovery = success.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'First 10K - is it just double the 5K training?',
                'post': 'Can comfortably run 5K. Signed up for 10K in 12 weeks. Do I just run twice as much? Or is there specific 10K training approach?',
                'responses': [
                    '10K training is similar to 5K but emphasizes endurance more. Build your long run to 8-10 miles (beyond race distance). Weekly mileage should be 25-30 mpw. Add tempo runs (20-25 min at comfortably hard pace). Keep one speed session (6x800m at 5K-10K pace). The 10K requires more aerobic endurance than 5K.',
                    'I transitioned from 5K to 10K by: 1) Increasing weekly mileage from 15 to 25 mpw, 2) Building long run from 6 to 10 miles, 3) Adding weekly tempo run (3-4 miles at 10K pace), 4) Keeping speed work but longer intervals (1000m-1200m instead of 400m). Took 10 weeks to feel ready.',
                    'The 10K is more aerobic than 5K. Focus on: building endurance through higher weekly mileage (25-30 mpw), one threshold run weekly (25-30 min at tempo), one long run (8-10 miles), one speed session (5x1K or 3x1-mile). The 10K requires sustained hard effort, not pure speed.',
                    'Build your base first. Get comfortable running 4-5x per week totaling 20-25 miles. Then add quality: Tuesday - tempo run (15-20 min at 10K effort), Thursday - intervals (4-6x1000m at 10K pace), Saturday - long run 8-9 miles easy. This structure prepared me well for 10K racing.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Breaking 50 minutes in 10K - training advice?',
                'post': 'Stuck at 52-53 minute 10Ks. Want to break 50. Currently running 20 mpw. What changes do I need to make?',
                'responses': [
                    'Increase mileage to 30-35 mpw over next 8-10 weeks. Add 5th run per week. Once at 30+ mpw, focus on tempo work: weekly 25-30 min run at 8:15-8:30 pace (slightly slower than goal pace). Also do: 5x1K at 8:00 pace (goal 10K pace). The increased volume makes biggest difference.',
                    'I broke 50 by doing: 1) Built to 32 mpw running 5 days, 2) Weekly tempo run (4 miles at 8:20 pace), 3) Weekly intervals (6x1000m at 7:50 pace with 2 min rest), 4) Long run 10 miles, 5) Two easy runs. The tempo runs were key - teaching body to sustain hard pace.',
                    'Focus on lactate threshold work. Do weekly threshold session: 2x10 minutes at 8:20 pace (your current 10K pace) with 2 min recovery. Over weeks, extend to 2x12 min, then 2x15 min. This trains your body to clear lactate and hold faster pace. Combined with 30 mpw base, you\'ll break 50.',
                    'More mileage plus tempo work. Build from 20 to 30 mpw (add easy miles). Add weekly tempo: start with 15 min at 8:30 pace, build to 30 min. Include 8-10 strides after easy runs 2x per week. Keep one speed session (5x800m at 7:45 pace). Sub-50 came after 12 weeks of consistent training.',
                ]
            },
            {
                'subreddit': 'running',
                'title': '10K race pacing - how hard should first 5K feel?',
                'post': '10K race this weekend. Trying to figure out pacing. Should first 5K feel easy? Comfortably hard? How much do I save for second half?',
                'responses': [
                    'First 5K should feel "comfortably hard" - you\'re working but not suffering. Think 7/10 effort. Second 5K pushes to 8-9/10. I aim for even splits or slightly negative (run second 5K 10-15 sec faster). Going out too fast (first 5K 20 sec faster than goal pace) always ends badly.',
                    'Target even pacing: if goal is 50 minutes, run each 5K in 25:00. First 5K should feel controlled and sustainable. Around 5K mark is when you commit - if feeling good, maintain or slightly increase pace. Final 2K you empty the tank. Practice goal pace in training so you know the feel.',
                    'The 10K is about pace judgment. Start at goal pace, assess at halfway. First 5K should feel like you could maintain it for another 5K (that\'s the right effort). In final 3K you progressively push harder. I aim for: mile 1-3 at goal pace, mile 4-5 at goal pace, mile 6+ push to finish line.',
                    'Run first 3K at controlled effort finding your rhythm (maybe 5-10 sec slower than goal pace), 3-7K at goal pace, final 3K progressively faster as you dig deep. This negative split approach feels better than dying in second half. The 10K requires patience - don\'t go out too hard.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Tempo runs for 10K - how to structure them?',
                'post': 'Keep hearing tempo runs are crucial for 10K. What exactly is tempo pace? How long? How often?',
                'responses': [
                    'Tempo pace is "comfortably hard" - you can speak short phrases but not hold conversation. For 10K training it\'s about 30-45 seconds per mile slower than 10K race pace. I do weekly tempo: 2 mile warmup, 20-25 minutes at tempo, 1 mile cooldown. This builds lactate threshold and mental toughness.',
                    'Lactate threshold runs are essential. Start with: 2x10 minutes at tempo pace (roughly 10K pace +30 sec/mile) with 2 min jog recovery. Over weeks build to: 3x10 min, then 2x15 min, eventually 30 minutes continuous tempo. Do once weekly. This teaches your body to sustain hard effort.',
                    'I structure tempo runs as: 10 min easy warmup, 20 min at tempo (feels like 7/10 effort, breathing hard but controlled), 10 min easy cooldown. Tempo pace for me is about 40 sec/mile slower than 5K pace or 20 sec/mile slower than 10K pace. Do every 7-10 days.',
                    'Progressive tempo works great: run 4-5 miles starting at easy pace, progressively getting faster, finishing last mile at 10K pace. This teaches pace control and builds ability to push when tired. Alternative: cruise intervals - 4x1-mile at tempo with 1 min rest. Both develop threshold.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)
    
    def generate_half_marathon_threads(self):
        """Generate comprehensive half marathon training threads"""
        
        threads = [
            {
                'subreddit': 'running',
                'title': 'First half marathon - is 12 weeks enough training time?',
                'post': 'Signed up for half marathon 12 weeks away. Currently running 15-20 mpw comfortably. Is 12 weeks sufficient or should I have started sooner?',
                'responses': [
                    '12 weeks is plenty with your base. I trained for my first half starting from 18 mpw and it worked great. Built to 30-35 mpw over the 12 weeks. Long run progressed from 8 to 12 miles. Finished strong in 1:52.',
                    'With 15-20 mpw base you\'re in good shape. Standard half marathon plans are 12-14 weeks. Focus on progressive long run building (add 1 mile every 2 weeks) and maintaining consistency. I peaked at 35 mpw week 10, tapered weeks 11-12.',
                    'Twelve weeks is the standard. Build weekly mileage 10% per week max. I went: Week 1 = 20 miles, Week 10 = 38 miles (peak), Week 11 = 30 miles, Week 12 = 15 miles (taper/race). Long runs built from 8 to 12 miles. Perfect progression.',
                    'More than enough time. I did my first half with only 10 weeks training starting from scratch. You already have a base which puts you ahead. Build long run to 11-12 miles, add one tempo or interval session weekly, easy runs the rest. You\'ll be fine.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'How long should my longest run be before half marathon?',
                'post': 'Training for first half marathon (13.1 miles). Should my longest training run be 13 miles, or can I race successfully with a 10-11 mile long run?',
                'responses': [
                    'I peaked at 11 miles for my first half and it was fine. On race day the adrenaline and taper carry you those extra 2 miles. Going beyond 11-12 miles in training adds injury risk without much benefit. Quality over distance.',
                    'Standard advice is 10-12 miles max. I did a 13-mile run 3 weeks before my half and it wrecked me - took two weeks to recover. Second half marathon training I capped long runs at 11 miles and felt much better on race day.',
                    '12 miles is the sweet spot. Long enough to build endurance, short enough to recover from. I did 12-mile long runs twice during training (weeks 8 and 10), then tapered. On race day the final 1.1 miles was uncomfortable but manageable with race adrenaline.',
                    'Some people do 13+ mile runs in training but not necessary. I built to 10 miles and ran 1:48 half marathon. The race atmosphere and proper taper will carry you through. Focus on consistent weekly mileage, not one super long run.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Half marathon pacing strategy - even splits or negative splits?',
                'post': 'Running first half marathon next month. Goal is 1:45 (8:00/mile pace). Should I aim for even 8:00 pace throughout or start slower and pick it up?',
                'responses': [
                    'Even pacing is safest for first half. Run every mile at 8:00 pace. The last 3 miles will feel hard regardless, but at least you won\'t blow up from going out too fast. I tried to negative split my first half (8:15 then 7:45) and fell apart at mile 10.',
                    'I recommend slightly conservative start: miles 1-3 at 8:05, miles 4-10 at 8:00, miles 11-13 at 7:50-7:55 if feeling good. This saves your legs early and lets you finish strong. Every half marathon PR I\'ve run has been negative split.',
                    'The first 5K should feel almost easy. That\'s your signal you\'re pacing correctly. If you\'re breathing hard at mile 2, you went out too fast. I aim for first 5K at 8:05 pace, second 5K at 8:00, last 5K at 7:55. Controlled aggression.',
                    'Even splits for your first. You don\'t know how you\'ll feel at mile 10 yet. Run 8:00s the whole way. After you have a few halfs under your belt, then you can experiment with negative splitting. But first race: consistency is king.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Half marathon fueling - how many gels?',
                'post': 'First half marathon in 3 weeks. How many gels should I take? I\'m planning on 1:50 finish time. When should I take them?',
                'responses': [
                    'For a 1:50 half I\'d take 1-2 gels max. One at mile 7, possibly another at mile 11 if feeling low. Practice this on long runs. Some people don\'t need any gels for half marathon - depends on your body. I take one at mile 7 and water at every station.',
                    'I don\'t take gels for half marathon - just water. Your glycogen stores can handle 2 hours of running. I save gels for marathon and longer. That said, if taking a gel makes you feel better psychologically, go for it. Just practice in training first.',
                    'One gel at mile 6-7 works for me. Any earlier and it\'s not needed, any later and it doesn\'t kick in before finish. Take it with water from aid station. For 1:50 finish time (fairly quick pace) your body will appreciate the carbs around halfway point.',
                    'Test in training! I thought I needed 2 gels but on my 12-mile long runs I felt fine with just one at mile 7. On race day I took one gel at mile 7 with water. Finished strong at 1:48. Everyone\'s different - find what works for you in training.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Running my first half marathon - what to expect?',
                'post': 'Racing my first half marathon this weekend. Training went well, longest run was 11 miles. What should I expect on race day? Any surprises I should prepare for?',
                'responses': [
                    'The first 3 miles will feel easy - DON\'T get sucked into going out too fast. Stick to your pace plan. Miles 4-9 will feel comfortable. Miles 10-13 will hurt more than training runs because you\'re racing. The last mile always feels long. Trust your training and you\'ll be fine.',
                    'Race atmosphere is electric - way different from training runs. You\'ll feel tempted to go faster than planned. Resist this for first 5 miles. Also the finish line excitement will carry you through when legs are tired. I got emotional finishing my first half - it\'s special.',
                    'Expect: crowded start (don\'t panic, it thins out by mile 2), aid stations every 2 miles (practice grabbing water on the run), people cheering you on (weirdly motivating), and the last 2 miles feeling WAY longer than in training. But you\'ll finish and feel amazing.',
                    'The mental game matters more than expected. Around mile 9-10 you\'ll want to slow down - that\'s normal. Break the race into chunks: first 5 miles, next 5 miles, final 5K. Focus on the current segment only. And smile - you\'re running 13.1 miles!',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'How much should I taper before half marathon?',
                'post': 'Half marathon is in 2 weeks. Currently running 35 mpw. How much should I reduce mileage for taper? When should taper start?',
                'responses': [
                    'Two-week taper is standard for half. Week before race: drop to 25 miles. Race week: 12-15 miles. I keep my Tuesday workout (5 miles with some race pace) week before race, then all easy running race week except some strides Thursday.',
                    'From 35 mpw I dropped to: 2 weeks out = 28 miles, race week = 15 miles. Did my last long run (8 miles easy) 2 weeks before race. Race week was all easy runs plus strides mid-week to stay sharp. Felt fresh but not flat on race day.',
                    'Don\'t taper too much - common mistake. I cut from 35 to 25 mpw race week, did some strides Wednesday, rested Friday, easy 2 miles Saturday, race Sunday. You want fresh legs but not dead legs. Some people taper too hard and feel sluggish on race day.',
                    'My race week taper: Monday 5 easy, Tuesday 5 easy with 8x20sec strides, Wednesday 4 easy, Thursday 3 easy, Friday rest, Saturday 2 easy miles, Sunday RACE. Total 19 miles. This kept me sharp while allowing recovery. Finished with a PR.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Ideal weekly mileage for half marathon training?',
                'post': 'What\'s a good weekly mileage target for half marathon training? I want to run sub-1:45. Currently at 25 mpw.',
                'responses': [
                    'For sub-1:45 half (8:00 pace), aim for 35-40 mpw at peak. I trained at 38 mpw and ran 1:42. Build from your current 25 mpw by adding 3-4 miles per week. One long run (10-12 miles), one workout (tempo or intervals), rest easy runs.',
                    'I trained at 32 mpw and ran 1:44. Quality matters more than quantity for half marathon. Make sure your one weekly workout is solid (tempo run or intervals), long run is progressive (8-12 miles), everything else is easy recovery miles.',
                    'General guidelines: sub-2:00 = 25-30 mpw, sub-1:45 = 35-40 mpw, sub-1:30 = 40-50 mpw. But these vary by runner. Some people run fast on less mileage with smart training. Focus on consistency and quality workouts.',
                    'Build to 35-40 mpw over 10-12 weeks from your current 25. That leaves room for proper long run (12 miles), speed work (6-7 miles including warm-up/cool-down), and 4-5 easy runs. This structure got me from 1:52 to 1:44 in one training cycle.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Best tempo run workout for half marathon?',
                'post': 'Want to add tempo runs to half marathon training. How long should they be and at what pace? Goal is 1:40 half (7:38 pace).',
                'responses': [
                    'For 1:40 goal, do tempo runs at 7:45-7:55 pace for 5-6 miles. This is slightly slower than race pace but held for meaningful distance. Warm up 10-15 minutes, tempo 5-6 miles, cool down 10 minutes. I did this weekly and my threshold improved dramatically.',
                    'Progressive tempo runs work great: start at easy pace, gradually speed up, finish at race pace. Example: 2 miles at 8:30, 2 miles at 8:00, 2 miles at 7:40. This builds both endurance and speed. Helped me PR my half by 4 minutes.',
                    'I did steady-state tempo: 6 miles at 7:50 pace (slightly slower than 7:38 goal). The sustained effort at near-race pace builds lactate threshold which is critical for half marathon. Do this once per week, 10 days before race do shorter version (4 miles).',
                    'Tempo runs should feel "comfortably hard" - breathing is labored but controlled. For your 7:38 goal, run 4-6 miles at 7:45-8:00 pace once per week. Start with 4 miles, build to 6 miles over 6-8 weeks. This workout is KEY for half marathon success.',
                ]
            },
            {
                'subreddit': 'firstmarathon',
                'title': 'First half marathon training - where to start?',
                'post': 'Can run 5K comfortably (30 minutes). Want to do half marathon in 4 months. What training plan? How much mileage needed?',
                'responses': [
                    'You need 12-14 week training plan. Start by building base to 20 mpw running 4 days per week. Build long run from 6 to 12 miles (add 1 mile every other week). Add weekly tempo run (20-30 min at moderate pace). By race week you should peak at 30-35 mpw. Hal Higdon Novice plan is great template.',
                    'Half marathon training progression: Weeks 1-4 build mileage to 20-25 mpw with long run reaching 8 miles. Weeks 5-8 maintain volume, long run builds to 10-11 miles, add tempo work. Weeks 9-12 peak at 30-35 mpw, long run hits 12 miles, then taper. Focus on consistency over speed for first half.',
                    'I trained for first half marathon: Monday rest, Tuesday 4 miles easy, Wednesday 5 miles easy, Thursday 3 miles with strides, Friday rest, Saturday long run (building from 7 to 12 miles), Sunday 3-4 miles recovery. Total 20-30 mpw. Simple but effective. Finished in 2:05.',
                    'Build aerobic base first. Weeks 1-6: run 4x per week, build total mileage to 20 mpw, long run reaches 8-9 miles. Weeks 7-10: maintain 25 mpw, add tempo runs (20 min moderate pace), long run to 11-12 miles. Weeks 11-12: taper. You don\'t need speed work for first half marathon.',
                ]
            },
            {
                'subreddit': 'firstmarathon',
                'title': 'Breaking 2 hours in half marathon - realistic?',
                'post': 'Current half PR is 2:15. Training seriously for 3 months. Is sub-2 hours achievable? What pace per mile? What training needed?',
                'responses': [
                    'Sub-2 requires 9:09 pace for 13.1 miles. With 2:15 PR (10:20 pace) you need to drop 1:10 per mile - that\'s aggressive but possible with dedicated training. Need: 35-40 mpw, weekly tempo runs (6-7 miles at 9:20-9:30), weekly intervals (5x1K at 8:50-9:00), long runs with race pace segments. Give it 12-16 weeks.',
                    'I went from 2:18 to 1:58 in 6 months. Training: built to 40 mpw, added weekly quality - Tuesday tempo (6 miles at 9:20 pace), Thursday intervals (6x1000m at 8:45 pace), Sunday long run 13-15 miles with middle 6-8 at goal pace. Consistency and progressive overload were key.',
                    'Breaking 2 hours requires solid aerobic base (40+ mpw) plus speed work. Weekly structure: one tempo run at half marathon pace, one interval session (mile repeats or 1200m repeats), one long run (12-14 miles) with race pace segments, rest are easy miles. Take 16 weeks minimum to build properly.',
                    'Sub-2 half is very achievable from 2:15. Focus on: 1) Build weekly mileage to 35-40, 2) Weekly tempo at 9:15-9:25 pace (30-35 min), 3) Weekly speed work (5-6x1K at 8:50 or 6x800m at 8:35), 4) Long runs with progressive pace (start easy, finish last 4-5 miles at 9:10-9:20). Consistent training beats everything.',
                ]
            },
            {
                'subreddit': 'firstmarathon',
                'title': 'Half marathon long run - how far should it go?',
                'post': 'Training for half marathon (13.1 miles). Should long run go beyond race distance? Stop at 12 miles? Go to 14-15?',
                'responses': [
                    'Peak long run should be 12-13 miles - close to race distance but not beyond. I did 12-miler 2 weeks before race, 8-miler week before, then raced. Going longer than race distance isn\'t necessary for half marathon and risks overtraining. Save the extra effort for race day.',
                    'I peaked at 14 miles in training and felt over-prepared for 13.1. The race felt manageable because I\'d done longer in training. Build long run to 10 miles over first 8 weeks, then do 12 miles, then 14 miles, then taper. The extra distance gives confidence.',
                    'Stop at 12 miles. Half marathon is short enough that you don\'t need to exceed race distance in training. Build progressively: 8, 9, 10, 11, 12 miles over 10-12 weeks. Do some long runs with last 3-4 miles at race pace to practice sustained effort. That\'s adequate preparation.',
                    'My coach had me do 13-14 mile long runs. The reasoning: race day adrenaline and taper make 13.1 feel easier than training runs. Also built mental confidence - "I\'ve run farther in training so race distance is no problem." Worked well but isn\'t strictly necessary.',
                ]
            },
            {
                'subreddit': 'firstmarathon',
                'title': 'Half marathon fueling - do I need gels or sports drinks?',
                'post': 'Race is 13.1 miles, probably 2 hours for me. Do I need to fuel during race or can I go without? Never practiced fueling in training.',
                'responses': [
                    'For 2-hour effort you probably don\'t NEED fuel but taking one gel at mile 7-8 can help. Practice this in training. I take one gel around 45-50 minute mark, plus drink water at aid stations. Better to have energy boost than bonk in final miles.',
                    'I don\'t fuel for half marathon (finish under 1:50) but my slower training partners take one gel at mile 7. If you\'re running 2+ hours, your glycogen stores get depleted. Test in training: try long run with and without gel to see if you notice difference. Hydration at aid stations is essential regardless.',
                    'Sub-90 minute half you don\'t need fuel. Over 2 hours, fuel helps. Take one gel at mile 6-7 with water. Also practice drinking at aid stations without stopping - grab cup, drink while running, toss. Slowing to walk at aid stations costs time. Practice everything in training.',
                    'I use sports drink at aid stations (miles 3, 6, 9, 11) plus one gel at mile 7. This keeps energy up for final miles. But many people run half marathon without fueling fine. If you\'re not fueling, make sure breakfast 2-3 hours before race is substantial (bagel, banana, peanut butter).',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)
    
    def generate_marathon_training_threads(self):
        """Generate comprehensive marathon training threads"""
        
        threads = [
            {
                'subreddit': 'firstmarathon',
                'title': 'Marathon fueling - how many gels and when?',
                'post': 'First marathon in 6 weeks. I\'ve been practicing with gels on long runs but unsure about race day strategy. How many gels should I plan for? When do I start taking them?',
                'responses': [
                    'I used 6 gels for my first marathon - one every 45 minutes starting at mile 6. That\'s roughly 100 calories every 5 miles. Practice the EXACT strategy on your last few long runs. Also took salt tabs at miles 10 and 18. Finished strong without bonking.',
                    'Rule of thumb: 30-60g carbs per hour after the first hour. I take one gel (25g carbs) every 40 minutes starting at mile 5. That\'s about 5-6 gels total for a 3:45 marathon. Also sip water at every aid station. Practice this rhythm on 18+ mile long runs so it\'s automatic on race day.',
                    'Don\'t overdo gels - your gut can only process 60g carbs per hour max. I take 4-5 gels total: mile 6, 10, 14, 18, and sometimes 22 if struggling. Each gel is 100 calories. Always take with water to help absorption. More important: start fueling BEFORE you feel low energy.',
                    'Experiment in training! I thought 6 gels would be fine but my stomach rebelled on race day. Switched to 3 gels + sports drink at every aid station for remaining carbs. Everyone\'s gut is different - find what works in training and DO NOT try anything new on race day.',
                    'My strategy: gel at miles 6, 9, 12, 15, 18, 21. That\'s 6 total spread evenly. Also drink sports drink at every other aid station. This combo gave me 250-300 calories per hour which prevented bonking. Practiced same pattern on 20-milers.',
                ]
            },
            {
                'subreddit': 'firstmarathon',
                'title': 'How slow should my easy runs really be during marathon training?',
                'post': 'Marathon plan calls for "easy pace" but I see people online running 9-10 min miles for easy when their marathon pace is 8 min. I feel guilty running 10:30 pace when my goal MP is 9:00. Am I being too slow?',
                'responses': [
                    'No you\'re doing it RIGHT! Easy runs should be 1-2 min per mile slower than marathon pace. My goal MP is 8:30 and my easy runs are 9:45-10:15. The easy runs build aerobic base and allow recovery between hard workouts. If you go too fast on easy days, you\'ll be too tired for quality workouts.',
                    'There\'s no such thing as "too slow" on easy days. I run easy pace at 10:00/mile and race marathons at 7:45 pace. That 2+ minute difference is NORMAL. Easy pace should be fully conversational. If you can\'t chat comfortably, you\'re running too hard. Save the speed for designated workout days.',
                    '80/20 rule: 80% of miles should be EASY, 20% can be hard. My easy pace is embarrassingly slow (10:30) but my marathon PR is 3:38 (8:20 pace). The slow easy miles allow me to absolutely crush my tempo runs and intervals. Don\'t let ego dictate easy pace - let physiology.',
                    'Your easy pace is perfect. 10:30 for someone targeting 9:00 marathon pace is ideal. The easy runs develop mitochondria, capillaries, and aerobic enzymes. They also allow neuromuscular recovery so you can hit your quality workouts hard. Ignore pace police - trust the science.',
                ]
            },
            {
                'subreddit': 'AdvancedRunning',
                'title': 'Marathon pacing strategy - even splits vs negative splits?',
                'post': 'Training for sub-3 marathon (6:50 pace). Should I target even 6:50 splits throughout or go out slightly slower and negative split? Which approach works better?',
                'responses': [
                    'Negative splits are SAFER for most runners. I went out at 6:55 pace for first half, picked it up to 6:45 second half, finished at 2:58. The controlled first half saved my legs. Most people who blow up in marathons went out too fast. Better to finish strong than crawl to the line.',
                    'Even splits are the most efficient IF you can execute. I targeted 6:52 pace and hit every 5K within 3 seconds of goal. Finished at 3:00:15. The key is discipline - don\'t get sucked into faster early pace even if you feel good at mile 3. Trust your plan and trust your training.',
                    'Slightly positive splits (first half a bit faster) can work for elites but dangerous for most. I tried going out at 6:45 hoping to "bank time" but blew up at mile 20 and finished 3:08. Next marathon I ran conservative 6:55 first half, 6:48 second half, hit 2:59. Patience pays off.',
                    'Run by EFFORT not pace early on. First 10K should feel easy even if pace is goal MP. Miles 7-20 should feel moderate/controlled. Miles 20-26 you can push if feeling good. My last marathon: 6:55, 6:52, 6:50, 6:45 average per 10K. That progression led to 2:56 finish.',
                ]
            },
            {
                'subreddit': 'firstmarathon',
                'title': 'First marathon - when does hitting the wall happen?',
                'post': 'Keep hearing about "hitting the wall" or "bonking" in marathons. What does it feel like and when does it typically happen? How do I prevent it?',
                'responses': [
                    'The wall typically hits between miles 18-22 if you go out too fast or don\'t fuel properly. It feels like your legs are made of concrete, pace drops dramatically, and you question all your life choices. Prevention: conservative first half pacing, take gels every 45 minutes starting at mile 5-6, don\'t skip training long runs.',
                    'I hit the wall at mile 20 of my first marathon. Suddenly I couldn\'t hold 8:30 pace, slowed to 9:45. Legs were dead, breathing was fine but muscles wouldn\'t respond. Cause: went out too fast (8:00 first half instead of 8:30) and didn\'t take enough gels. Bonking is real and it\'s brutal.',
                    'The wall happens when glycogen depletes and your body switches to fat metabolism (which is less efficient). Most runners hit it around mile 20 if they don\'t fuel properly. I\'ve run 5 marathons: bonked in 2 of them (poor fueling), negative split the other 3 (disciplined pacing + consistent gels).',
                    'To prevent the wall: 1) Don\'t go out too fast - first half should feel easy, 2) Take gels every 45min starting early, 3) Do your long runs in training - they teach your body to spare glycogen, 4) Don\'t skip taper - tired legs hit the wall earlier. It\'s avoidable with smart planning.',
                ]
            },
            {
                'subreddit': 'firstmarathon',
                'title': 'Marathon training - how many 20 mile runs should I do?',
                'post': 'Training for first marathon in 16 weeks. How many 20+ mile long runs should I do? I\'ve heard everything from one to four.',
                'responses': [
                    'I did two 20-milers in my 16-week plan: one at week 12, one at week 15. Both at easy pace. That was perfect - gave me confidence without overtraining. Some people do three but injury risk increases. Two quality 20-milers is the sweet spot for most runners.',
                    'One good 20-miler is MINIMUM. I did three during my training: week 10 (easy pace), week 13 (with last 6 miles at marathon pace), week 16 (easy pace). The progression built both physical and mental readiness. But listen to your body - more isn\'t always better.',
                    'Quality over quantity. I did two 20-mile runs but also did several 18-milers. The cumulative time on feet matters more than one magic number. Build long run from 12 to 18 to 20 to 18 to 20 to 18 to taper. That\'s two twenties with recovery weeks between.',
                    'Standard marathon plans have 2-3 twenty-milers. I followed Hal Higdon Intermediate plan with two 20s (weeks 12 and 15). Felt prepared on race day. Going beyond three 20-milers seems like overkill and injury risk. The race itself is your longest run.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'What to eat morning of marathon?',
                'post': 'Marathon is at 7am this Sunday. What should I eat for breakfast and when? Currently I eat nothing before long runs but they\'re only 2 hours, marathon will be 4+ hours.',
                'responses': [
                    'Wake up 3 hours before race (4am for 7am start). Eat: 2 pieces toast with peanut butter, 1 banana, coffee. This gives time to digest and bathroom visit before race. I\'ve done this for 6 marathons - works perfectly. Simple carbs + familiar foods = no GI issues.',
                    'My race morning: wake 2.5 hours before, eat 1 bagel with jam + banana + coffee, then sip water until race start. Practice this EXACT breakfast on a long run to make sure your stomach tolerates it. Never try new foods on race day.',
                    'I do: plain bagel + honey + small banana, eaten 2-3 hours before race. That\'s about 400-500 calories which sustains me until I start taking gels at mile 6. Also coffee for the routine and digestion. Keep it simple and familiar.',
                    'Some people can eat big breakfast (pancakes, eggs) but I keep it light: 2 slices white toast with Nutella + banana + coffee. Eaten 2.5 hours before race. White bread digests fast. The key is PRACTICE this on long runs - don\'t wing it on race day.',
                ]
            },
            {
                'subreddit': 'AdvancedRunning',
                'title': 'Marathon training mileage - how much is enough?',
                'post': 'Training for first marathon, goal is sub-3:30 (8:00 pace). Currently running 35 mpw. Should I build to 50 mpw or can I get away with 40-45 mpw?',
                'responses': [
                    'For sub-3:30, 45-50 mpw at peak is reasonable. I trained at 48 mpw and ran 3:28. The key is quality: one long run (18-20 miles), one tempo or pace run, one speed session, rest easy. Hit those three quality days consistently and you\'ll be ready.',
                    'I ran 3:25 on 42 mpw peak. It\'s possible with smart training. My structure: Sunday long run (18-20), Tuesday tempo (8-10 miles), Thursday intervals (8x800m or 6x1K), rest were easy. Quality over junk miles. But some runners need more volume - depends on your background.',
                    'General guidelines: sub-4:00 = 35-40 mpw, sub-3:30 = 45-50 mpw, sub-3:00 = 55-65 mpw. But these vary. Build from your 35 mpw to 45-48 mpw over 12-16 weeks. Don\'t force 55 mpw if your body isn\'t adapted. Injury negates any fitness gains.',
                    'I trained at 52 mpw for 3:18 marathon. Higher mileage gives you more aerobic development and resilience in final miles. But build gradually - add no more than 10% per week. If you\'re injury-prone, stay at 40-45 mpw with quality workouts. Smart < hard.',
                ]
            },
            {
                'subreddit': 'firstmarathon',
                'title': 'Marathon taper madness - feel slow and sluggish, is this normal?',
                'post': 'Two weeks before marathon. Reduced mileage for taper. Now every run feels slow and my legs feel heavy. Am I losing fitness? Should I run more to test myself?',
                'responses': [
                    'TAPER MADNESS is totally normal. Your legs feel heavy because they\'re actually storing glycogen and repairing muscle damage from training. The "sluggish" feeling means the taper is WORKING. Do NOT test yourself with a hard run. Trust the process - you\'ll feel amazing on race day.',
                    'I went through same panic before my first marathon. Easy runs felt awful during taper week. Questioned everything. Then race day I felt like I had rocket boosters. The taper lethargy is your body recovering - it\'s a GOOD thing. Resist the urge to do "one more hard run" to prove fitness.',
                    'This is why it\'s called taper madness - everyone goes through it. You feel slow because there\'s no training stimulus triggering adrenaline. Your actual fitness is higher than ever but you can\'t feel it until race day. Stay the course, trust your training, run easy all week.',
                    'Taper week I always feel like I\'m going to have my worst race ever. Then I show up and PR. It\'s mind games. Your body is supercompensating - absorbing all the training stress. Those heavy legs are full of glycogen. On race day with adrenaline and taper boost, you\'ll be shocked how good you feel.',
                ]
            },
            {
                'subreddit': 'firstmarathon',
                'title': 'Marathon pacing strategy - even splits vs negative splits?',
                'post': 'Training for first marathon. Should I aim for even splits (same pace entire race) or negative splits (faster second half)? Goal time 4:15. What pacing strategy do experienced marathoners recommend?',
                'responses': [
                    'Even splits are safest for first marathon. Start conservative, finish strong if you have energy. I aimed for even 9:45 pace throughout, ended up running 9:40 last 10K because I had gas left. Much better than bonking at mile 20.',
                    'Negative splits sound great in theory but VERY hard to execute in marathon. Most people go out too fast. I recommend slightly positive splits: run first half 2-3 min slower than goal, make up time in second half if feeling good. This prevents bonking.',
                    'Rule of thumb: run first 20 miles with your head, last 6.2 with your heart. Start 15-20 sec/mile slower than goal pace. Miles 1-13 should feel absurdly easy. You\'ll thank yourself at mile 22. My first marathon I went out too fast - paid dearly at mile 18.',
                    'Even splits = smart strategy. But build in buffer: if goal is 9:00 pace (3:56 finish), run 9:10-9:15 first half. This gives cushion for slowdown. I ran 9:15 first half, 9:25 second half for 4:02 finish. Close to goal and felt strong.',
                ]
            },
            {
                'subreddit': 'AdvancedRunning',
                'title': 'Marathon pacing zones - how to use heart rate?',
                'post': 'Marathon in 8 weeks. Training with HR monitor. What heart rate zones for race day pacing? Currently: Z2 = 140-155, Z3 = 155-165, Z4 = 165-175. Where should marathon pace fall?',
                'responses': [
                    'Marathon should be upper Z2 to lower Z3 (roughly 70-80% max HR). I target 75-78% max HR for marathon. Start at 72-74% first 10K, settle into 75-77% middle miles, allow drift to 80-82% final 10K as fatigue sets in. This keeps effort steady even as pace may slow.',
                    'HR-based pacing is superior to pace-based for marathons. Environmental factors (heat, hills, wind) affect pace but HR shows true effort. I keep HR at 150-158 entire race (my 75-80% zone). Pace varies but effort stays constant. Finished strong at Chicago doing this.',
                    'First 10 miles: stay in low Z2 (feels ridiculously easy). Miles 10-20: upper Z2 to Z3. Miles 20-26.2: let HR drift into Z3/Z4 as you push. The discipline of starting easy (HR 145-150 for me) prevents bonking. I see people at 165+ HR at mile 5 - they all blow up.',
                    'Use HR as guardrail not target. Don\'t exceed 80% max HR before mile 20. I run by feel/pace but glance at HR to ensure I\'m not redlining early. If HR creeping above 160 (my 82%) before mile 18, I slow down regardless of pace. Saved my race multiple times.',
                ]
            },
            {
                'subreddit': 'firstmarathon',
                'title': 'Starting too fast - how to hold back at marathon start?',
                'post': 'Keep reading about not starting too fast but adrenaline is REAL. How do you actually pace yourself at the start when everyone is flying past you? Mental strategies needed.',
                'responses': [
                    'Set your watch to ONLY show HR first 5 miles, not pace. This forces you to run by effort. I was going 8:20 pace when I should\'ve been at 8:50 - watch showed HR at 165 (too high). Slowed down, finished strong. Seeing fast pace early is dangerous.',
                    'Run first mile 30 seconds slower than goal pace. MINIMUM. Feels weird, people will pass you, ignore them. You\'ll see them again at mile 20 when they\'re walking. I ran first mile at 9:30 (goal was 9:00), finished at 3:56. Patience wins marathons.',
                    'Find someone with your goal time on their back and stick with them. I found a 4:00 pacer, followed religiously for 20 miles. Took discipline to not chase faster people early. But we passed SO MANY people in second half. Pacers are life-savers.',
                    'Start in corral BEHIND your actual pace group. If you\'re 9:00 pace, start in 9:30 corral. This forces you to navigate through people = slower start = better pacing. By mile 3-4 you find your rhythm. Starting too fast in front corral is race-killer.',
                ]
            },
            {
                'subreddit': 'AdvancedRunning',
                'title': 'Sub-3 hour marathon pacing - race execution strategy?',
                'post': 'Targeting 2:59 marathon (6:51 pace). Trained consistently, long runs at 7:20-7:30, tempos at 6:40. Race day execution strategy for sub-3? How conservative at start?',
                'responses': [
                    'For sub-3 attempt: run first 10K at 6:55-6:57 pace (20-30 sec slower than goal). Miles 6-18 at 6:50-6:52. Miles 18-23 at 6:48-6:50. Final 5K whatever you have left - usually 6:40-6:45 if paced correctly. Bank 90 sec cushion early, use it wisely.',
                    'Sub-3 requires precision. I ran even 6:51 splits through 20 miles, then 6:45 average for final 10K. Key: don\'t go under 6:48 before mile 13 no matter how good you feel. The temptation is real. Stay disciplined. I had 2:58:34 with this strategy.',
                    'Mile markers strategy: hit halfway (13.1) at 1:30:30 (10 sec slow), 20 miles at 2:17:20 (even pace), finish strong. This builds in buffer for fatigue. Every sub-3 I\'ve run, second half was 1-2 min slower than first but still under 3:00 total.',
                    'Environmental conditions matter at sub-3 pace. Hot day? Add 30 sec/mile to all pacing targets. Hilly course? Even more conservative. I blew my sub-3 attempt going 6:50 on hot day. Next attempt (cooler day), ran 6:55 first half, finished 2:59:12. Know your limits.',
                ]
            },
            {
                'subreddit': 'firstmarathon',
                'title': 'First marathon training - how long do I need?',
                'post': 'Currently run 20 mpw, longest run is 8 miles. How long does marathon training take? Thinking about race in 6 months - is that enough time?',
                'responses': [
                    'Six months is perfect for first marathon. Standard plans are 16-20 weeks but you need base building first. Spend 12 weeks building to 30-35 mpw with long run reaching 12 miles. Then 16-week marathon-specific plan. Your timeline gives you both base building and specific training.',
                    'You need 16-18 week marathon plan AFTER establishing solid base. From 20 mpw, spend 8 weeks building to 30 mpw (long run to 12 miles), then start 16-week plan that peaks at 40-50 mpw with 20-mile long runs. Total 24 weeks (6 months) is ideal for first marathon.',
                    'I spent 20 weeks total: 8 weeks base building (20 to 35 mpw), 12 weeks marathon specific (built to 45 mpw with 20-miler). The base phase is crucial - rushing into marathon plan without adequate base leads to injury. Six months lets you build properly and safely.',
                    'Minimum is 16 weeks but that assumes you start at 30+ mpw. From 20 mpw, give yourself 24 weeks: first 8 weeks build base, next 12 weeks follow marathon plan, final 2-3 weeks taper. This gives body time to adapt to increased stress without injury.',
                ]
            },
            {
                'subreddit': 'firstmarathon',
                'title': 'Marathon weekly mileage - how much is enough?',
                'post': 'Training plans vary wildly. Some say 40 mpw is enough, others say 55-60 minimum. What weekly mileage actually prepares you for marathon?',
                'responses': [
                    'For first marathon, 40-45 mpw peak is adequate if you run consistent long runs (18-20 miles). I peaked at 42 mpw, did three 20-milers, finished first marathon in 4:15. More mileage helps but isn\'t essential for finishing. Focus on long run quality over total weekly volume.',
                    'Higher mileage correlates with better marathon times BUT more injury risk. For sub-4 hour goal, 40-50 mpw is sufficient. For sub-3:30, aim for 50-60 mpw. For sub-3, need 60-70+ mpw. Build gradually - adding 5 mpw every 2-3 weeks. Don\'t jump from 30 to 50 mpw quickly.',
                    'I trained at 35-40 mpw and finished first marathon in 4:30. Could I have trained more? Yes. But I stayed healthy and finished strong. Better to train at sustainable volume and finish than overtrain, get injured, and not make it to start line. Quality over quantity for first marathon.',
                    'The 20-mile long run matters more than weekly mileage for first marathon. I averaged 38 mpw but did four 20-milers and two 22-milers. Felt prepared for 26.2. If you can consistently hit 40 mpw with long runs reaching 20 miles, you\'ll finish. More volume helps you finish faster.',
                ]
            },
            {
                'subreddit': 'firstmarathon',
                'title': 'Marathon long runs - how many 20-milers do I need?',
                'post': 'Training plan has one 20-mile run 3 weeks before race. Should I do more 20-milers? Seems like one isn\'t enough to prepare for 26.2.',
                'responses': [
                    'I did three 20-milers (weeks 16, 14, and 12 before race) and felt well-prepared. The first one was brutal, second was manageable, third felt controlled. Multiple 20-milers build confidence and teach body to handle distance. Plus you can practice race pace, fueling, and gear.',
                    'Quality over quantity with 20-milers. I did two: one at easy pace to learn distance, one with miles 14-18 at marathon pace to practice race effort. That was enough combined with other long runs (18, 16, 14 miles). Too many 20-milers risks overtraining and injury.',
                    'Standard advice is 2-3 twenty-milers with last one 3 weeks before race. I did: 20 miles easy pace (week 16), 20 miles with last 6 at marathon pace (week 14), 12-14 miles (week 12), taper. This progression built endurance and confidence without excessive fatigue.',
                    'One 20-miler is minimum, three is ideal. Schedule them 3-4 weeks apart: first at easy conversational pace to survive the distance, second with some marathon pace segments, third at controlled steady pace. Space them adequately for recovery. The 20-miler teaches mental toughness as much as physical endurance.',
                ]
            },
            {
                'subreddit': 'firstmarathon',
                'title': 'Hitting the wall at mile 20 - how to prevent it?',
                'post': 'Hear horror stories about "the wall" around mile 20. What causes it? How do I avoid completely falling apart in final miles?',
                'responses': [
                    'The wall is glycogen depletion. Prevention: 1) Train with long runs (20+ miles) to teach body fat burning, 2) Don\'t start race too fast (most common mistake), 3) Fuel properly - gel every 45 min starting at mile 6, 4) Practice race pace in training so it feels sustainable. Proper pacing prevents the wall.',
                    'I hit the wall hard at mile 22 in first marathon - went from 9:00 pace to 11:00+ pace. Mistakes: started too fast (8:30 first few miles), didn\'t fuel enough (only 2 gels total), long runs were only 18 miles. Second marathon: conservative start, gel every 5 miles, multiple 20-milers in training. No wall.',
                    'The wall happens when you run faster than your aerobic system can support and deplete glycogen. Solutions: adequate base training (40+ mpw), long runs teaching fat oxidation, conservative race pacing (first half should feel easy), proper fueling (200-250 calories per hour after mile 10).',
                    'Prevent the wall through training: do multiple 20-mile runs, practice marathon pace in training, do some long runs at faster than marathon pace to build lactate threshold. On race day: start conservatively, fuel early and often, run even splits. The wall is avoidable with proper preparation.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)
    
    def generate_ultra_marathon_threads(self):
        """Generate ultra marathon training threads"""
        
        threads = [
            {
                'subreddit': 'ultrarunning',
                'title': 'First 50K - how different from marathon training?',
                'post': 'Ran 4 marathons, fastest 3:25. Signed up for a trail 50K (31 miles). How should I adjust training? Is it just "run more miles" or fundamentally different approach?',
                'responses': [
                    'Ultras are more about TIME on feet than pace. I built from 50 to 65 mpw for my first 50K. Key difference: LONG runs got much longer. I did 4-5 hour long runs (23-28 miles depending on terrain) vs marathon training where 3 hours was max. Also practiced eating real food while running.',
                    'Back to back long runs are game-changer for ultra training. Saturday: 16-20 miles, Sunday: 12-16 miles on tired legs. This teaches your body to run when fatigued. For 50K I peaked at 60 mpw with multiple weeks of 35+ mile weekends. Power hiking practice is also crucial for climbs.',
                    'Trail ultras require VERTICAL training. If your 50K has 4000ft elevation gain, do hill training. Long climbs at moderate effort, practice power hiking steep sections. I did 2 hill sessions per week plus weekend long runs on trails with similar terrain to race. The climbing strength was essential.',
                    'Mental approach is different. Marathon is "suffer for 3 hours." Ultra 50K is "keep moving forward for 5-7 hours." I trained my mind to be patient, to eat/drink on schedule even when not hungry. Did 5-6 hour training runs at SLOW pace (11-12 min/mile) to build that endurance.',
                ]
            },
            {
                'subreddit': 'ultrarunning',
                'title': 'Transitioning from gels to real food in ultra - what worked?',
                'post': 'Training for first 50-miler. I can handle gels for marathon distance but 8-10 hours on gels sounds horrible. How do you transition to eating real food while running?',
                'responses': [
                    'Start practicing on long training runs. I introduced real food gradually: gels for first 15 miles, then switched to PB&J quarters, boiled potatoes with salt, potato chips. The savory food was crucial after hours of sweet gels. By race day my gut could handle anything.',
                    'Salted boiled potatoes are MAGIC in ultras. Easy to digest, quick carbs, salt for electrolytes. I also pack: mini PB&J sandwiches, Tailwind drink mix, a few gels for emergencies. Practice eating while moving - don\'t stop at aid stations, grab food and keep moving.',
                    'My ultra nutrition: Hours 1-3 gels + sports drink, Hours 3-6 alternate between gels and real food (PB pretzels, bananas, Oreos), Hours 6+ whatever sounds good (quesadillas, soup, chips, candy). Key is variety - palate fatigue is real. Can\'t eat same thing for 10 hours.',
                    'Practice drinking calories too. I use Tailwind drink mix (200 calories per bottle) which provides carbs without eating. Supplement with solid food every 60-90 minutes: pb crackers, fig bars, stroopwafels. This approach - drinkable calories + periodic solid food - got me through 50 miler without GI disaster.',
                ]
            },
            {
                'subreddit': 'ultrarunning',
                'title': 'How slow should I run my ultra? Pacing advice?',
                'post': 'First 50K ultra in 2 months. Marathon PR is 3:30 (8:00 pace). What pace should I target for 50K? Seems like it should be way slower?',
                'responses': [
                    'WAY slower. Your 50K pace will be 1:30-2:00 per mile slower than marathon pace. I race marathons at 7:45 and my 50K pace is 9:30-10:00 depending on terrain. Ultras are about sustainable effort, not speed. Start conservative - it\'s a long day.',
                    'First rule of ultras: start slower than you think. I went out at 9:00 pace feeling great (my marathon pace is 8:15), hit the wall at mile 20, finished averaging 10:30. Second ultra I started at 10:00, finished averaging 9:45. Discipline early = strong finish.',
                    'Don\'t think pace, think EFFORT. Uphills will be 12-15 min/mile power hiking, downhills might be 8:00 pace, flats around 9:30. Your average pace will be 9:30-10:30 for a 50K. Focus on consistent effort, not pace numbers. Walk the steep climbs, run the runnable sections.',
                    'My 50K pacing strategy: first 10K feel easy (like warm-up), second 10K feel comfortable, third 10K feel moderate, last 11K push if feeling good. Most people blow up from racing the first half. Ultra success = patience and consistency.',
                ]
            },
            {
                'subreddit': 'ultrarunning',
                'title': 'Ultra running with hiking - when to walk vs run?',
                'post': 'Training for first ultra. Everyone says you\'ll walk some sections. How do I know when to walk vs when to run? Is walking a sign of weakness?',
                'responses': [
                    'Power hiking steep uphills is FASTER and more efficient than slow jogging them. If hill is 10%+ grade, hike it. You\'ll pass people who are stubbornly jogging 15 min/mile while you power hike 14 min/mile with lower heart rate. Walking is smart strategy, not weakness.',
                    'General rule: if you can\'t hold a conversation while running uphill, you should be walking. I walk anything steeper than 8% grade and run everything else. My first ultra I tried to run every step - burned out at mile 20. Second ultra I walked steep sections early, finished strong.',
                    'Elite ultra runners walk the steep stuff. It\'s not weakness, it\'s efficiency. I walk any hill where my HR climbs above 85% max. This keeps me aerobic and preserves leg muscles. Then I run hard on flats and downhills where I have advantage over pure hikers.',
                    'Practice run/hike transitions in training. I do long runs with 5 min run / 1 min hike intervals to prepare for ultra pacing. On steep climbs I shift immediately to power hike without ego. This strategy took me from DNF in first ultra to finishing 50K strong in second attempt.',
                ]
            },
            {
                'subreddit': 'ultrarunning',
                'title': 'Crew and pacers for first ultra - necessary?',
                'post': 'Running first 50K ultra. Do I need crew support or can I rely on aid stations? What about pacers?',
                'responses': [
                    'For 50K aid stations are usually sufficient - they\'re every 5-8 miles typically. I ran my first 50K solo, no crew, and it was fine. But having crew is NICE - they can carry extra supplies, give motivation, adjust your plan based on conditions. Not necessary but helpful.',
                    'Pacers aren\'t allowed until late miles in most 50Ks (usually mile 20+). For 50K I\'d skip pacer - you\'re only out there 5-7 hours. Save pacers for 50-miler or 100K where you\'re running through night. Focus on self-sufficiency for your first 50K.',
                    'I had crew at miles 15 and 25 of my 50K. They had backup supplies (fresh socks, more gels, Coke, pretzels) which was clutch when I ran out of gels at mile 18. Also emotional boost seeing familiar faces. But plenty of people finish without crew - aid stations stock enough.',
                    'Drop bags are alternative to crew. Most ultras let you leave bags at certain aid stations. Pack: extra gels, socks, salt tabs, real food you like, backup headlamp. This gives you crew-like support without needing actual people standing around for hours. Best of both worlds.',
                ]
            },
            {
                'subreddit': 'ultrarunning',
                'title': 'First 50K - how different from marathon?',
                'post': 'Done three marathons (3:45 PR). Signed up for 50K trail race. How should training change? Is it basically a long marathon or completely different beast?',
                'responses': [
                    '50K is marathon plus extra long run. Training differences: 1) Back-to-back long runs (20 miles Saturday, 15 miles Sunday) to teach running on tired legs, 2) More vertical if trail race - add hill workouts, 3) Practice aid station eating (real food not just gels), 4) Slower overall pace, more focus on time on feet than speed.',
                    'The 50K is more about endurance than speed. I trained by: building weekly mileage to 50-55, doing 22-24 mile long runs, adding back-to-back weekend runs (long run Saturday, medium-long Sunday), hiking with weighted vest for strength. Time on feet matters more than pace. Finished first 50K feeling strong.',
                    'If 50K is on trails, elevation matters more than distance. I trained on roads for marathons then struggled with first trail 50K because of climbs. Specific training: weekly hill workout, practice power hiking steep sections, build leg strength, train on terrain similar to race. Also practice eating solid food while running.',
                    '50K is great stepping stone to ultras. Train like marathon but: add more mileage (peak 55-60 mpw), do longer long runs (24-26 miles), practice back-to-backs, train on trails if race is trail, practice fueling strategy (I eat every 30-45 min during ultras vs every 45-60 in marathon). Mental approach is different too - slow down and enjoy it.',
                ]
            },
            {
                'subreddit': 'ultrarunning',
                'title': '50-mile training - how to prepare for this distance?',
                'post': 'Completed 50K. Want to step up to 50-miler. How much more training is needed? What weekly mileage? How long should longest training run be?',
                'responses': [
                    '50-mile training: peak mileage 60-70 mpw, longest run 30-35 miles (or 5-6 hours time on feet), back-to-back long runs (25+20 miles), focus on eating while running. I spent 20 weeks building: first 8 weeks to 55 mpw, next 8 weeks maintained volume with longer long runs, final 4 weeks taper. Vertical training crucial if hilly course.',
                    'The jump from 50K to 50-mile is significant. Training differences: longer time on feet (my 50-miler took 9 hours), need to practice eating real food, aid station strategy critical, night running if slower. I did two 30-mile training runs and several 25-milers. Back-to-back weekend runs essential for teaching tired-leg running.',
                    'I trained with: 60 mpw average, one 30-mile long run, two 28-mile long runs, four 24-mile long runs, plus back-to-back weekends (22+16, 20+14, etc). Also practiced fueling strategy - eating 200-250 cal per hour starting early. The 50-miler is mental game as much as physical. Trained 24 weeks total.',
                    'Build to 65-70 mpw over 16 weeks. Do longest run 6-7 weeks before race (30-32 miles or 5-6 hours). Practice fueling extensively - stomach issues end more ultra races than fitness. Train on similar terrain to race. Add strength training (squats, lunges) for muscular endurance. Mental preparation is huge - 50 miles is LONG.',
                ]
            },
            {
                'subreddit': 'ultrarunning',
                'title': 'Ultra fueling strategy - what works for long races?',
                'post': 'Marathon fueling is gels every 45 min. But ultras are 6-12+ hours. What do you actually eat during ultra? How much? Worried about stomach issues.',
                'responses': [
                    'Ultra fueling is individual but general rule: 200-300 calories per hour. I rotate: gel, then banana/boiled potatoes at aid station, then PB&J quarter, then gel, repeat. Also salt tabs every hour. The key is eating BEFORE you\'re hungry. Practice extensively in training - what works at mile 10 may not work at mile 35.',
                    'My 50-mile fuel plan: Hours 1-3 use gels and sports drink. Hours 4+ switch to real food (PB&J, pretzels, bananas, boiled potatoes, Coke). I eat 200-250 cal per hour consistently. Also take salt tabs or consume salty food. The variety helps - taste fatigue is real in ultras. Practice on long training runs.',
                    'Stomach management is crucial. I fuel early and often: gel at mile 3, then every 30-40 minutes alternating gels and real food (crackers, cookies, fruit). Drink to thirst, not a schedule - overhydration causes problems. Also: Tums or antacids for stomach upset, caffeine in later stages for mental boost.',
                    'Everyone\'s stomach is different - you MUST test in training. I can handle gels for 3-4 hours then need real food. My go-to: PB&J, quesadilla pieces, M&Ms, chips, Coke. I eat 150-200 cal per hour (less than some recommend but what my stomach tolerates). Also crucial: electrolytes - salt tabs every 45-60 min prevent cramping.',
                ]
            },
            {
                'subreddit': 'ultrarunning',
                'title': '100-mile training - is this even possible for normal people?',
                'post': 'Dream is to complete 100-miler. Seems impossible. What training does this actually require? How long? What background needed?',
                'responses': [
                    '100-miler is achievable with proper preparation. Typical progression: 5K → 10K → Half → Marathon → 50K → 50-mile → 100K → 100-mile over 2-3 years. For 100-miler specifically: need 60-70 mpw for 6+ months, longest training runs 40-50 miles, back-to-back long runs, practice overnight running, dial in fueling perfectly. Mental preparation is 50% of the battle.',
                    'I completed first 100-miler after 4 years of running progression. Training: 24 weeks of 55-65 mpw, four training runs over 30 miles (longest was 40), multiple back-to-back weekend runs, practiced night running with headlamp, tested all gear and fueling. The race took 26 hours. It\'s achievable but requires serious commitment.',
                    'You don\'t need to be elite but you need experience. Recommended: complete at least 2-3 fifty-milers first. For 100-mile training: 20-24 weeks, peak mileage 65-75 mpw, longest run 35-40 miles (or 6-8 hours), back-to-back long runs, vertical training, practice eating while tired/nauseous. Also train mind - meditation and visualization help.',
                    'Normal people finish 100-milers regularly - you just need patience and consistency. My approach: built base to 60 mpw over 6 months, then 20-week plan with long runs building to 40 miles, strength training for injury prevention, practiced all race logistics. Finished in 28 hours on first attempt. Start with shorter ultras first to learn what works for YOUR body.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)
    
    def generate_injury_prevention_threads(self):
        """Generate injury prevention threads"""
        
        threads = [
            {
                'subreddit': 'running',
                'title': 'IT band syndrome - what actually fixed it for you?',
                'post': 'Dealing with outer knee pain (IT band) that gets worse around mile 4-5. Rest for a week, come back, same issue. Foam rolling isn\'t helping much. What worked for you?',
                'responses': [
                    'IT band issues are usually WEAK GLUTES, not tight IT band. I started doing clamshells (3x20) and single-leg deadlifts (3x12) 3x per week. Within 2 weeks the knee pain disappeared. The IT band was compensating for weak hip stabilizers. Strengthen the glutes and core - that fixed it for me.',
                    'Foam rolling the IT band itself doesn\'t work because IT band is fascia, not muscle. Instead foam roll your GLUTES and TFL (side of hip above the IT band). I also did hip mobility exercises and reduced mileage by 30% for 3 weeks. Came back gradually and IT band issues never returned.',
                    'Form issue caused mine. I was overstriding and crossover running (feet crossing center line). Fixed by widening my stride slightly and increasing cadence from 165 to 175 spm. Also added glute strengthening. The combination resolved IT band pain completely within a month.',
                    'What worked: 1) Stop running for 2 full weeks, 2) Do hip strengthening daily (clamshells, monster walks, fire hydrants), 3) Get gait analysis - turned out I needed more supportive shoes, 4) Return to running SLOWLY - started with run/walk. Been pain-free for 6 months now.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Runner\'s knee (PFPS) - how long until I can run again?',
                'post': 'Sharp pain under kneecap when running, especially on downhills. Diagnosed as patellofemoral pain syndrome (runner\'s knee). Doctor said strengthen quads. How long does this typically take to resolve?',
                'responses': [
                    'PFPS took me 6 weeks to resolve with dedicated strength work. Daily routine: 3x15 straight leg raises, 3x12 step downs, 3x20 terminal knee extensions with band. Also iced after strengthening sessions. Started with walk/jog program at week 5, fully running by week 8. Patience is key.',
                    'Runner\'s knee is usually from weak VMO (inner quad muscle). I did split squats, box step-ups, and wall sits daily for 4 weeks. Pain reduced significantly by week 3. Returned to easy running week 5, back to full training week 7. Haven\'t had issues since - but I still do knee strengthening 2x per week maintenance.',
                    'Mine took 8 weeks because I kept "testing it" too early and re-aggravating it. Once I committed to FULL rest for 3 weeks and did quad strengthening religiously (lunges, single-leg squats, leg extensions), it healed properly. Returned with run/walk protocol for 2 weeks then gradually built mileage. Now at 40 mpw pain-free.',
                    'Physical therapy accelerated my recovery. PT identified weak quads AND tight hip flexors as cause. 5 weeks of targeted work: quad strengthening, hip flexor stretching, glute activation. Combined with complete running rest first 3 weeks. Started running again week 4 with PT clearance. Total 7 weeks from injury to normal training.',
                ]
            },
            {
                'subreddit': 'AdvancedRunning',
                'title': 'Plantar fasciitis prevention strategies?',
                'post': 'Had PF twice in last 3 years. Worried about another flare-up as I build marathon mileage. What daily habits prevent PF? Currently at 45 mpw aiming for 55.',
                'responses': [
                    'PF prevention routine that works for me: 1) Calf stretches (straight leg and bent knee) 2x daily, 2) Roll foot on frozen water bottle every evening, 3) Wear supportive shoes ALL THE TIME, even at home, 4) Don\'t increase mileage more than 10% weekly. Been doing this 2 years, no PF recurrence despite 60 mpw.',
                    'Calf strength is KEY. I do 3x20 calf raises (single-leg, off step edge) 4x per week. Strong calves reduce stress on plantar fascia. Also stretch calves after EVERY run, 60 seconds each side. And I replaced all my old shoes - turns out I was running in shoes with 400+ miles. New shoes every 350 miles now.',
                    'My PT said most PF comes from tight calves and weak feet. Prevention: 1) Calf stretching daily, 2) Foot strengthening exercises (toe curls, towel scrunches, arch lifts), 3) Don\'t go barefoot at home, 4) Massage foot with lacrosse ball nightly. Also I built to 55 mpw GRADUALLY over 8 weeks, not 4.',
                    'What helped me: switched from high-drop shoes (12mm) to moderate-drop (6mm) to strengthen feet and calves naturally. Made transition SLOWLY over 6 months. Also added eccentric calf exercises 3x per week. This approach strengthened the entire posterior chain and PF hasn\'t returned in 18 months of training.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Shin splints from hell - nothing seems to work',
                'post': 'Chronic shin splints every time I try to build mileage above 20 mpw. Tried new shoes, compression socks, ice, rest. What am I missing? About to give up on running.',
                'responses': [
                    'Form issue might be root cause. I had chronic shin splints until I fixed my overstriding. Landing with foot in front of body puts massive force on shins. Work on landing with foot under hips, increase cadence to 170-180 spm. I did this and shin splints vanished within 2 weeks.',
                    'Anterior tibialis strengthening: do toe raises daily (3x20 reps). Stand on heels, lift toes toward shin, hold 2 seconds. This was the missing piece for me. Also build mileage VERY slowly - max 5% per week instead of usual 10%. Took me 20 weeks to get from 20 to 35 mpw but no shin pain.',
                    'Surface matters more than people think. I got recurring shin splints running on concrete sidewalks. Switched to asphalt roads and dirt trails (softer surfaces) and problems disappeared. Also check your shoes - if they\'re collapsed or worn unevenly, that causes shin issues.',
                    'Don\'t give up! I struggled with shin splints for 2 years. What finally worked: complete break from running (6 weeks), dedicated shin strengthening program, returned with run/walk intervals, built VERY slowly (added just 2 miles per week). Took 4 months to get back to 25 mpw but been injury-free 18 months since.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Achilles tendonitis - caught it early, what now?',
                'post': 'Noticing some achilles soreness after runs. Not severe yet but I know it can get bad. What should I do RIGHT NOW to prevent it from getting worse?',
                'responses': [
                    'Stop running immediately for 1-2 weeks. Achilles injuries are NOT to be messed with - they can sideline you for months if ignored. I felt some achilles tightness, kept running, ended up with 4 months off. Don\'t make my mistake. Rest now, save your season.',
                    'Eccentric calf drops saved my achilles. Stand on step on ball of foot, lower heel below step level slowly (3-4 seconds), repeat 15x, do 3 sets, twice daily. This strengthens the achilles tendon specifically. Also ice after workouts and stretch calves religiously.',
                    'Reduce mileage by 50% immediately. Replace running with cross-training (bike, swim, elliptical) to maintain fitness. Do heel drops daily (eccentric exercises). Wear supportive shoes always. I caught mine early, took 3 easy weeks, and it resolved without requiring complete rest.',
                    'Get it looked at by PT or sports doc. Achilles pain can be tendonitis, tendinosis, or worse. Early treatment makes huge difference. I did 4 weeks of PT (eccentric exercises, soft tissue work, gait analysis) and caught it before it became chronic. Now I do maintenance strengthening to prevent recurrence.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)

    def generate_nutrition_hydration_threads(self):
        """Generate nutrition and hydration threads"""
        
        threads = [
            {
                'subreddit': 'running',
                'title': 'What to eat morning of long run? Need fuel but worried about GI issues.',
                'post': 'Long runs are 16-18 miles now. Currently eating nothing before, just coffee. Starting to feel depleted around mile 12. What works for early morning fuel without stomach problems?',
                'responses': [
                    'I wake up 2 hours before long run and eat: 1 bagel with peanut butter + 1 banana + coffee. The 2-hour gap lets it digest. This fuels me through 20-mile runs without GI issues. On race day I do same thing, wake up 2.5 hours early to eat and digest.',
                    'Simple carbs work best for me: 2 pieces of white toast with honey, consumed 90 minutes before run. White bread digests fast. I also sip water slowly for that 90 minutes. Can handle 18-20 miles on this. Tried oatmeal once - too heavy, felt bloated entire run.',
                    'Experiment in training to find YOUR fuel. I do: 1 Clif Bar + 16oz water 60-90 minutes before. My training partner does banana + energy waffle. Another friend eats nothing but takes first gel at mile 3. Test different approaches on long runs to see what your stomach tolerates.',
                    'Less is sometimes more. I tried eating big meals before long runs and always felt sluggish. Now I have 1 banana + small handful almonds + coffee 45 minutes before. For runs over 2 hours I take gels starting at mile 6 (one every 45 minutes). This minimalist approach works better for my sensitive stomach.',
                ]
            },
            {
                'subreddit': 'firstmarathon',
                'title': 'Caffeine strategy for marathon - yes or no?',
                'post': 'I\'m a daily coffee drinker (2 cups). Should I have caffeine before marathon? During? I\'ve heard conflicting advice about GI issues and performance benefits.',
                'responses': [
                    'If you\'re already a coffee drinker, DON\'T skip it on race day. I have 1 large coffee 2 hours before race. Then I take caffeinated gels at miles 14 and 20. The caffeine boost in late miles helps a lot. Never had GI issues because I practice this on long runs.',
                    'Caffeine definitely helps performance but PRACTICE in training. I take one caffeinated gel at mile 18 during marathon. That\'s it. Too much caffeine makes me jittery and need bathroom. The single gel at mile 18 gives mental and physical boost exactly when I need it.',
                    'I avoid caffeine on race day even though I drink it daily. Had BAD experience at mile 8 needing urgent bathroom stop. Now I skip morning coffee, use regular (non-caffeinated) gels. Still PR\'d without caffeine by focusing on pacing and nutrition.',
                    'Strategic caffeine worked for me: normal coffee before race (maintaining regular routine), then caffeinated gels at miles 16 and 21. Studies show 3-6mg per kg bodyweight improves endurance. For 150lb runner that\'s 200-400mg total. I spread it out to avoid GI distress.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Hydration strategy for summer marathon training?',
                'post': 'Training through summer heat for fall marathon. How much should I drink before/during/after long runs? Currently just drinking when thirsty but wondering if I need more structure.',
                'responses': [
                    'Drink to thirst works for most people but in heat you need to be proactive. I drink 16-20oz water 2 hours before long run, then carry handheld and drink 4-6oz every 20 minutes during run. After run: 16-24oz water with electrolyte tab. This prevents dehydration without overdrinking.',
                    'For summer training I pre-hydrate heavily day before long run. Drink water constantly Friday for Saturday long run. Morning of: 16oz water with breakfast. During run: aim for 20-24oz per hour (I carry two handhelds). Lost 4lbs on long run despite drinking - that\'s normal sweat loss.',
                    'Electrolytes are KEY in heat. Plain water isn\'t enough when sweating heavily. I use Nuun tabs in water bottle during long runs. Also take salt tabs at miles 8 and 14 on 18+ mile runs. This prevents hyponatremia and cramping. Game-changer for summer training.',
                    'Monitor your pee color - should be light yellow. Dark yellow = dehydrated. Clear = overhydrated. I weigh myself before/after long runs to track fluid loss. Goal is to replace 75% of weight lost during run. If I lose 4lbs, I drink 48oz (3lbs) in next 2-3 hours.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Best recovery drink after hard workouts?',
                'post': 'What should I drink after speed workouts or long runs to optimize recovery? Chocolate milk? Protein shake? Gatorade? Overwhelmed by options.',
                'responses': [
                    'Chocolate milk is legit - perfect ratio of carbs to protein (4:1) for recovery. I drink 16oz chocolate milk within 30 minutes of finishing hard workouts or long runs. It\'s cheap, tastes good, and research backs it up. No need for expensive recovery drinks.',
                    'I make protein smoothie: 1 scoop whey protein, 1 banana, 1 cup milk, handful spinach, ice. Blend and drink immediately post-workout. This gives protein for muscle repair, carbs for glycogen replacement, plus vitamins. More nutritious than chocolate milk.',
                    'Honestly just regular food works fine if within 60-90 minutes. I finish hard workout, shower, then eat normal breakfast (eggs, toast, fruit). The post-workout "anabolic window" is overhyped. As long as you eat properly within 2 hours, you\'re good.',
                    'Gatorade (or any sports drink) immediately after, then real food 30-60 minutes later. The sports drink replaces electrolytes and starts glycogen replenishment. Then I eat meal with protein and carbs (chicken + rice, or eggs + toast). This two-step approach works great.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)

    def generate_mental_strategies_threads(self):
        """Generate mental strategies threads"""
        
        threads = [
            {
                'subreddit': 'running',
                'title': 'Mental tricks to get through tough miles?',
                'post': 'Miles 18-22 of my long runs are brutal mentally. Legs feel okay but my mind wants to quit. What mental strategies work for you during the hard miles?',
                'responses': [
                    'I break it into small chunks. Miles 18-22 becomes: run to next mile marker (just 1 mile!), then next one, then next. I NEVER think about total remaining distance - only the next immediate goal. This makes it manageable. Also helps to count strides for tough segments.',
                    'Mantras work for me. When it gets hard I repeat "strong, smooth, relaxed" with breathing rhythm. Or "I\'ve trained for this." Sounds cheesy but having a phrase to focus on prevents negative thoughts from spiraling. Practice mantras in training so they\'re automatic.',
                    'I play the "what\'s working" game. Instead of focusing on what hurts, I scan my body for what feels GOOD. "Breathing is steady. Arms are loose. Core is engaged." Shifting focus to positives changes my mindset. Usually something feels okay even when it\'s hard.',
                    'Music playlist timed to hard miles. Miles 18-22 is when my most pump-up songs hit. The energy boost from music is real. I also visualize finishing strong - imagine that feeling crossing the finish line. Mental rehearsal of success gets me through low points.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'How to stay motivated during winter training?',
                'post': 'Training for spring marathon but it\'s dark, cold, and miserable here. Motivation is tanking. How do you stay consistent through winter months?',
                'responses': [
                    'I signed up for spring races when motivated (summer), so winter me HAS to train. The registration fee and race date hold me accountable when motivation disappears. Also joined a running group - way easier to show up when people expect you.',
                    'Treadmill became my friend. I know it\'s boring but being able to train in warmth made huge difference. I do speed workouts and tempo runs on treadmill watching shows. Save outdoor runs for easy runs on decent weather days. Survival > purity.',
                    'Embrace the suck. I bought good cold weather gear (layers, gloves, headlamp) and committed. First 10 minutes outside always suck, then I warm up. The mental toughness from winter training gives huge confidence boost come race day. Weather is an advantage if you train in it.',
                    'I track my training and set mini-goals. Weekly mileage goals, consecutive run streak, total miles per month. Seeing progress on spreadsheet keeps me going when external motivation fades. Also promise myself post-run hot chocolate - small rewards work.',
                ]
            },
            {
                'subreddit': 'firstmarathon',
                'title': 'Managing pre-race anxiety - how do you calm nerves?',
                'post': 'Marathon is in 3 days and I\'m freaking out. Can\'t sleep, obsessing over pace, worried about hitting the wall. How do you manage race anxiety?',
                'responses': [
                    'Remember: your training is done. Nothing you do in next 3 days will improve fitness. Your job now is just to REST, eat well, hydrate, and trust your training. I write down my race plan, then literally don\'t think about it again until race morning. What\'s done is done.',
                    'Pre-race jitters are NORMAL. Every marathon I\'m anxious for 2-3 days before. Race morning I\'m surprisingly calm - the nerves transform into excitement. Channel the anxiety into final preparations: lay out race outfit, test nutrition plan one last time, visualize success.',
                    'I do relaxation breathing: 4 seconds in, 6 seconds out, repeat for 5 minutes. This activates parasympathetic nervous system (rest mode). Also helps to write down all worries on paper, then write rational responses. "What if I bonk?" → "I\'ve trained properly and have fueling plan."',
                    'Talk to other runners online or in real life. Everyone is nervous before their first marathon. Sharing anxiety normalizes it. Also remember: tens of thousands of people finish marathons every weekend. You\'ve trained properly. You WILL finish. Trust the process.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Negative self-talk during runs - how to overcome?',
                'post': 'Mile 3 of every hard workout my brain starts: "This is too hard. You\'re not fit enough. Just quit." How do I shut down the negative thoughts?',
                'responses': [
                    'Call out the thought explicitly: "That\'s just fatigue talking, not truth." I literally argue back against negative voice. "I\'ve done harder workouts than this. My training says I\'m ready. This is supposed to feel hard." Counter every negative with a positive truth.',
                    'Reframe "I can\'t" to "I haven\'t yet." Instead of "I can\'t hold this pace," think "I haven\'t held this pace YET but I\'m building toward it." Small language shift changes everything. You\'re not failing, you\'re in process of succeeding.',
                    'Focus on process not outcome. Instead of worrying "will I finish?" focus on executing next step: "I\'m maintaining good form. I\'m breathing rhythmically. I\'m hitting my target splits." When you focus on doing the right things, the outcome takes care of itself.',
                    'I remember past successes. When negative voice says "you can\'t do this," I recall: "But I ran 20 miles at 8:30 pace 2 weeks ago. I crushed that tempo run last week. I AM fit enough." Past proof silences present doubt.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)

    def generate_gear_shoes_threads(self):
        """Generate gear and shoes threads"""
        
        threads = [
            {
                'subreddit': 'running',
                'title': 'How often should I replace running shoes?',
                'post': 'Heard 300-500 miles but my shoes still look fine at 400 miles. How do I know when shoes are actually worn out? Do miles really matter?',
                'responses': [
                    'Miles DO matter even if shoes look fine. Midsole compression happens before visual wear. I track mileage in Strava and replace at 350-400 miles. Signs shoes are done: less cushioning feeling, new aches/pains, visible wear on outsole. When in doubt, replace them.',
                    'I replace every 300 miles. Used to push to 450-500 but would develop knee pain around mile 400. Now I\'m strict about 300 mile limit - no injuries since. The cost of new shoes ($120-140) is way less than cost of injury (lost training, PT bills).',
                    'It varies by shoe and runner. Heavier runners need more frequent replacement. Cheaper shoes wear faster. I run in expensive carbon-plated shoes that last 250 miles max. My daily trainers last 400+. Track mileage and pay attention to how your body feels.',
                    'Pro tip: buy two pairs of same shoe. Rotate them. This extends total lifespan - letting cushion "recover" between runs. Also easier to notice when shoe is worn out by comparing to newer pair. I run in alternating shoes, replace at 350-400 miles each.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Best running shoes for beginners - where to start?',
                'post': 'Complete beginner, starting Couch to 5K. Overwhelmed by shoe options. Neutral vs stability? Cushioned vs minimal? What should I buy?',
                'responses': [
                    'Go to running specialty store and get fitted. They\'ll watch you walk/run, assess your gait, recommend appropriate shoes. Don\'t buy online for first pair - proper fit is crucial. I started with Brooks Ghost (neutral, cushioned) from local shop. Perfect beginner shoe.',
                    'Start with neutral, cushioned shoe unless you have known biomechanical issues. Most beginners do fine with: Nike Pegasus, Brooks Ghost, Asics Gel-Nimbus, Hoka Clifton. These are all forgiving, comfortable daily trainers. Don\'t overthink it for first pair.',
                    'Biggest mistake: buying shoes based on looks or brand. Get fitted at specialty store. They\'ll find shoe that works for YOUR foot, not what works for Instagram influencers. Your feet might need stability, might need wide toebox, might need extra cushion. Get professional help.',
                    'Budget $100-140 for quality shoes. You can find deals online but first pair should be fitted in-store. Once you know what works, you can hunt for deals on last year\'s model. But don\'t cheap out - good shoes prevent injuries and make running more enjoyable.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Do I need different shoes for long runs vs speed work?',
                'post': 'Training for marathon. Currently using same shoes for everything. Should I have separate shoes for long runs, speed workouts, and easy runs?',
                'responses': [
                    'Not necessary but can help. I use cushioned shoes (Hoka Clifton) for easy runs and long runs, lighter shoes (Nike Pegasus) for tempo runs and speed work. The variety is nice and might reduce injury risk by varying stress patterns. But not required.',
                    'I run everything in same shoe until marathon training. Then I added race shoes for speed work and race day - carbon-plated, responsive, lighter. Saved them for quality days and race. Daily trainers handled everything else. This two-shoe system worked great.',
                    'Multiple shoes is luxury not necessity. If budget allows, sure. But I trained for sub-3 marathon in single pair of shoes (rotated between two identical pairs for longevity). Focus on getting the RIGHT shoes more than having variety. One great shoe beats three mediocre shoes.',
                    'Recovery runs in max cushioned shoes (Hoka Bondi), workouts in faster shoes (Saucony Endorphin Speed), race in carbon super shoes. This progression made workouts feel snappier and preserved legs on easy days. Worth it for serious training but beginners can stick with one shoe.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Running watch vs phone - do I really need a GPS watch?',
                'post': 'Been running with phone in armband, tracking runs with Strava app. Everyone has running watches. Are they worth $200-400 or is phone fine?',
                'responses': [
                    'Phone works fine until you want: instant pace feedback, heart rate monitoring, interval timing, running without phone. I used phone for first year, then got Garmin. Can\'t imagine going back - the instant data and lighter load makes huge difference.',
                    'For casual running, phone is fine. For serious training, watch is worth it. Being able to see pace, heart rate, and distance at a glance (without pulling out phone) improves workouts significantly. Also nice to run without carrying bulky phone. I got Coros watch for $250 - no regrets.',
                    'Don\'t need expensive watch. Basic GPS watch ($150-200) does everything most runners need: track pace, distance, time. Fancier watches have music, maps, training plans, but not necessary. I run with Garmin Forerunner 55 - perfect for 95% of runners.',
                    'If you\'re happy with phone, keep using it. But watch is quality of life upgrade: lighter, more convenient, better data. I held off buying watch for 2 years, finally caved, immediately wondered why I waited. It\'s legitimately better. Save up and get one when budget allows.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)

    def generate_cross_training_threads(self):
        """Generate cross-training threads"""
        
        threads = [
            {
                'subreddit': 'running',
                'title': 'Best cross-training for runners - cycling, swimming, or something else?',
                'post': 'Want to add cross-training to support my running. What activities complement running best without causing injury or interfering with run workouts?',
                'responses': [
                    'Cycling is perfect - low impact, builds leg strength, improves aerobic capacity. I bike 2x per week (30-60 min moderate effort) on non-running days. Helped me increase fitness without adding running volume and injury risk. Easy on joints, hard on cardio.',
                    'Swimming if you have access to pool. Zero impact, full body workout, forces breathing control. I swim 2-3x per week between run days. It\'s active recovery that builds fitness. My marathon times improved when I added swimming - better upper body strength and aerobic capacity.',
                    'Strength training is underrated cross-training. Squats, deadlifts, lunges, core work. I do 2x per week, 30 minutes each session. Made me more injury-resistant and improved running economy. Strong hips/glutes/core = better running form and fewer injuries.',
                    'Mix of cycling and strength training works best for me. Cycling maintains cardio fitness on non-run days. Strength training (focusing on single-leg exercises, core, glutes) prevents imbalances and injuries. This combo lets me run higher mileage without breaking down.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'How much strength training should runners do?',
                'post': 'Keep hearing runners need to strength train. How often? What exercises? Will it make me too bulky and slow me down?',
                'responses': [
                    'Strength training will NOT make you bulky - that requires specific diet and training. For runners: 2x per week, 30-40 minutes, focus on single-leg exercises (split squats, step-ups, single-leg deadlifts), core work, and glute activation. This builds strength without bulk.',
                    'I do strength training Monday and Thursday (run days are Tues/Thurs/Sat/Sun). Focus on: squats, lunges, planks, glute bridges, calf raises. Body weight or light weights, higher reps (12-15). This maintains strength and prevents injury without interfering with running.',
                    'Minimal effective dose: 2x per week, 20-30 minutes each. 3-4 exercises: squats, deadlifts, single-leg work, core. That\'s it. Don\'t overcomplicate. The goal is injury prevention and power, not bodybuilding. I follow this and it helped me stay healthy through 55 mpw training.',
                    'Post-run strength training works great. After easy runs I spend 15-20 minutes on: 3x12 squats, 3x10 single-leg deadlifts each leg, 3x15 clamshells each side, 3x30sec planks. Already warmed up from run, and it doesn\'t require separate gym session. Consistency is easier this way.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Yoga for runners - worth it or waste of time?',
                'post': 'Lots of runners swear by yoga. Does it actually help running performance or just feel good? Worth dedicating time to it?',
                'responses': [
                    'Yoga helps with flexibility, balance, and mobility. I do 30-minute yoga flow once per week (YouTube videos). Noticed improvement in hip mobility and less tightness. Not magic for performance but helps recovery and injury prevention. Think of it as active stretching.',
                    'I was skeptical until I tried it. Do yoga for runners video (30 min) every Sunday after long run. The hip openers and hamstring stretches feel amazing. Also core strengthening built into yoga flows. My chronic hip tightness improved after adding yoga.',
                    'Yoga is helpful but not essential. If you enjoy it, great. If you hate it, regular stretching routine works too. I tried yoga for 3 months, didn\'t love it, switched to 15-minute daily stretching routine. Got same benefits without yoga-specific practice.',
                    'Balance and proprioception from yoga translated to better running form for me. Standing poses build single-leg stability which prevents ankle rolls and improves efficiency. Plus mental benefits - focusing on breath in yoga helped me stay calm during hard race efforts.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)

    def generate_weather_running_threads(self):
        """Generate weather-related running threads"""
        
        threads = [
            {
                'subreddit': 'running',
                'title': 'Running in heat and humidity - how to adapt?',
                'post': 'Summer training is brutal. 85F with 80% humidity. Should I slow down? How much? Feel like I\'m dying out there.',
                'responses': [
                    'Heat absolutely affects pace. Slow down 20-30 seconds per mile in hot/humid weather. I run 8:30 easy pace in spring, same effort is 9:00 pace in summer. It\'s not fitness loss, it\'s physics. Heart rate stays same, pace drops. Accept it and stay safe.',
                    'Run by EFFORT not pace in heat. If your normal easy runs are at 140 bpm, keep it at 140 bpm regardless of pace. In summer that might be 30-45 seconds per mile slower. Your cardiovascular system is working same (or harder) due to cooling demands.',
                    'Hydration is critical in heat. Pre-hydrate night before, carry water on runs over 45 minutes, replace lost fluids immediately after. I drink 8oz every 20 minutes during summer runs. Also run early morning (6am) or evening (7pm) to avoid hottest temps.',
                    'Heat adaptation takes 10-14 days. First week of summer training is worst. By week 2-3 your body adjusts - you\'ll sweat earlier, blood volume increases, heart rate lowers at same pace. Push through the first brutal weeks and it gets more manageable.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Winter running gear - what do I actually need?',
                'post': 'First winter training for spring marathon. What gear is essential vs nice-to-have? Don\'t want to spend $500 if not necessary.',
                'responses': [
                    'Essential: base layer (long sleeve technical shirt), running tights, gloves, beanie/headband. Nice-to-have: jacket, buff/neck gaiter, warmer gloves for very cold days. Start with essentials ($100-150 total), add other items as you figure out what you need.',
                    'Layer rule: dress like it\'s 15-20 degrees warmer than actual temp. You\'ll be cold first 5-10 minutes then perfect once warmed up. I run in 20F weather with: long sleeve base layer, light gloves, ear warmer, running tights. That\'s it. Don\'t overdress.',
                    'Invest in GOOD gloves and headwear - extremities get coldest. Cheap gloves won\'t cut it below 30F. I have light gloves (35-50F), medium gloves (20-35F), heavy mittens (below 20F). Rest of gear can be budget-friendly but protect your fingers and ears.',
                    'You don\'t need expensive running-specific winter gear. I wear: cheap base layer from Amazon, old sweatpants, generic beanie, work gloves. Works fine. Save money for good shoes. Winter gear doesn\'t need to be fancy - just needs to keep you warmish.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Running in rain - tips for staying comfortable?',
                'post': 'Seems to rain every time I have a run scheduled. Do I need rain jacket? How to prevent chafing? Any tips for wet weather running?',
                'responses': [
                    'Skip the rain jacket - you\'ll overheat. I run in same clothes as normal, accept I\'ll get wet. Wear hat/visor to keep rain off face. Use body glide or vaseline on nipples and between thighs to prevent chafing. Embrace the suck - you\'re going to get soaked anyway.',
                    'Light rain jacket for cold rain (45F or below), no jacket for warm rain (above 55F). The jacket prevents getting chilled in cold rain but isn\'t necessary when it\'s warm. Biggest issue is wet feet - changed socks after rainy runs prevent blisters.',
                    'Running in rain is actually awesome once you accept you\'ll get wet. Less crowded paths, cooler temps, feels badass. Tip: put your phone in ziplock bag. Wear old shoes (rain ruins shoes faster). And don\'t overdress - wet fabric against skin when hot is worse than rain.',
                    'Visor or hat is key accessory for rain. Keeps rain off face so you can see. I also wear synthetic fabrics (not cotton) which dry fast and don\'t get heavy when wet. Most important: commit to the run. Don\'t check weather, just go. Rain won\'t hurt you.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)

    def generate_beginner_first_mile_threads(self):
        """Generate beginner/first mile threads"""
        
        threads = [
            {
                'subreddit': 'running',
                'title': 'Can\'t run for even 1 minute straight - how to start?',
                'post': 'Completely out of shape. Tried running and could barely make it 30 seconds before gasping for air. Is running just not for me? How do beginners actually start?',
                'responses': [
                    'Start with walk/jog intervals. Walk 2 minutes, jog 30 seconds, repeat for 20 minutes. Do this 3x per week. After week 1, try 2 min walk / 1 min jog. Build gradually. I started unable to jog 45 seconds - now I run marathons. Everyone starts somewhere.',
                    'You\'re starting too fast! "Jogging" should be BARELY faster than walking. Slow down dramatically. Focus on just moving continuously rather than speed. I started at 15 min/mile "jogging" pace - felt silly but it worked. Speed comes later, consistency first.',
                    'Couch to 5K app saved me. Starts with 60-second jog intervals with walking between. Very gradual progression over 8-9 weeks. Takes you from zero to running 30 minutes continuously. Follow the plan exactly - don\'t skip ahead even if you feel good.',
                    'Your cardiovascular system needs time to adapt. What feels impossible now will feel easy in 3-4 weeks with consistent training. The key: run SLOW enough that you could speak in full sentences. If gasping for air, you\'re going too fast. Slow down more than you think necessary.',
                    'I was same way - 250 lbs, couldn\'t run to mailbox without dying. Started with: walk 20 minutes daily for 2 weeks just to build habit. Then added 30-second jog intervals. Six months later completed my first 5K. Be patient with yourself, celebrate small wins.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'How long until running feels less horrible?',
                'post': 'Two weeks into running. Every session still feels awful - gasping, heavy legs, wanting to quit. When does it get easier?',
                'responses': [
                    'Weeks 3-4 are when most people notice running feels less terrible. Your cardiovascular system is adapting. By week 6-8 you might actually start enjoying some runs. Stick with it - the breakthrough is coming. The first month is just surviving.',
                    'The mental shift happened for me around week 5. Suddenly runs that destroyed me in week 2 felt manageable. Your body is building new capillaries, strengthening your heart, improving oxygen delivery. It WILL get easier but you have to push through the adaptation phase.',
                    'Are you going slow enough? Most beginners try to run too fast and suffer unnecessarily. Run at conversational pace - you should be able to speak full sentences. If you can\'t, slow down. "Easy" runs should actually feel easy, not like suffering.',
                    'I felt like dying for first month. Then suddenly week 5 something clicked. My breathing was controlled, legs felt lighter. By week 8 I actually looked forward to runs. The transformation happens gradually then suddenly. Trust the process.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Side stitch every time I run - how to prevent?',
                'post': 'Getting sharp pain in my side (side stitch) during every run. Makes me stop. What causes this and how do I avoid it?',
                'responses': [
                    'Side stitches often from breathing pattern. Try: breathe deeply into belly not shallow chest, exhale forcefully, maintain rhythm. Also don\'t eat 2-3 hours before running. I used to get stitches constantly - focused on belly breathing and they disappeared.',
                    'When stitch hits: slow down or walk, press fingers into painful spot firmly while taking deep breaths. Usually resolves in 30-60 seconds. Prevention: proper warmup, don\'t start too fast, strengthen core. Most people grow out of side stitches after few months running.',
                    'I had chronic side stitches first 2 months. Fixed by: 1) Slower warmup - first 10 minutes very easy, 2) Breathing pattern - inhale 3 steps, exhale 2 steps, 3) Core strengthening exercises 3x per week. Haven\'t had stitch in 6 months now.',
                    'Side stitch is usually diaphragm spasm. Prevention: start runs slower, do proper warmup, avoid eating close to running, stay hydrated throughout day (not gulping water right before run). Also work on core strength - planks and dead bugs help.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Shin splints after every run - should I stop running?',
                'post': 'Week 3 of running and my shins hurt terribly after every run. Is my body telling me to quit? Or do I push through?',
                'responses': [
                    'DO NOT push through shin splints - they can become stress fractures. Take 5-7 days complete rest. Then restart with run/walk intervals, slower pace, softer surfaces. Also strengthen shins: toe raises daily (3x20 reps). I ignored shin pain and ended up with stress fracture - not worth it.',
                    'Shin splints usually mean: too much too soon, running surface too hard, wrong shoes, or overstriding. Solutions: reduce mileage by 50%, check if shoes are worn out or wrong type, run on softer surfaces (grass, trail, track vs concrete), shorten stride and increase cadence.',
                    'Rest until pain-free, then address the cause. I got shin splints from: 1) Old worn-out shoes (replaced them), 2) Running on concrete (switched to asphalt/track), 3) Increasing mileage too fast (backed off 30%). Also started doing shin strengthening. Problem solved.',
                    'Ice after runs, do calf stretches, strengthen anterior tibialis (muscle along shin). Also check your form - you might be overstriding (landing with foot far in front of body). I was heel striking with locked knee - learned proper form and shin splints went away.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)

    def generate_race_day_experience_threads(self):
        """Generate race day experience threads"""
        
        threads = [
            {
                'subreddit': 'running',
                'title': 'First race ever - what should I expect at the start line?',
                'post': 'Running my first 5K race next week. Never done organized race before. What happens? When do I show up? How does it all work?',
                'responses': [
                    'Arrive 45-60 min early. Find packet pickup (get bib number and timing chip). Pin bib to front of shirt. Attach timing chip to shoe. Use porta-potty (lines get long). Do light warmup jog 15 min before start. Line up by pace (don\'t start at front unless you\'re fast). When gun goes off, just go!',
                    'Race day logistics: park far away (close lots fill up), bring throw-away clothes for warmup (can discard at start), safety pin bib the night before, don\'t try new anything on race day (shoes, socks, shirt, shorts, breakfast - all tested in training), arrive early to avoid panic.',
                    'First race is exciting and overwhelming. Advice: 1) Don\'t line up too far forward (fast runners will pass you), 2) Don\'t start too fast (easy mistake with adrenaline), 3) Practice grabbing water while running before race, 4) Enjoy it! High-five kids, thank volunteers, smile.',
                    'The crowd energy is REAL. You\'ll feel tempted to start 20 seconds per mile faster than planned - resist! Stick to your pace plan. First mile should feel easy. The excitement will carry you through when legs get tired later. Trust your training.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Should I run the day before a race?',
                'post': 'Race is tomorrow. Should I run today? Rest completely? Do strides? What do experienced runners do?',
                'responses': [
                    'For 5K or 10K: easy 20-30 min with 4-6 strides (20 sec at race pace) to keep legs fresh. For half marathon or marathon: easy 15-20 min or complete rest. I always run day before races - keeps me loose and prevents feeling flat. Just keep it truly easy.',
                    'I take day before race completely off. Use the time for: laying out race clothes, checking weather forecast, planning logistics, eating good dinner, getting to bed early. Physical rest + mental preparation. Works better for me than running day before.',
                    'Easy shakeout run: 2-3 miles very easy pace, maybe 4x20 sec strides at end. This activates muscles without tiring them. I feel more springy on race day after light shakeout vs full rest. But never run hard day before race - recipe for dead legs.',
                    'It depends on the race. 5K - I run 3 easy + strides. Half marathon - 2 easy miles. Marathon - complete rest or 15 min easy. Longer the race, less I do day before. Key: whatever you do, keep it relaxed and easy.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)

    def _add_thread_from_dict(self, thread_dict):
        """Helper to add thread from dictionary format"""
        thread_id = f"running_{str(self.thread_counter).zfill(3)}"
        self.thread_counter += 1
        
        thread = {
            'thread_id': thread_id,
            'subreddit': thread_dict['subreddit'],
            'title': thread_dict['title'],
            'author': 'anonymous',
            'post_text': thread_dict['post'],
            'score': random.randint(45, 150),
            'num_comments': len(thread_dict['responses']),
            'created_utc': f"2024-{random.randint(1,12):02d}",
            'comments': []
        }
        
        for response_text in thread_dict['responses']:
            comment = {
                'author': 'anonymous',
                'text': response_text,
                'score': random.randint(20, 80)
            }
            thread['comments'].append(comment)
        
        self.threads.append(thread)

    def _add_thread(self, category, title, post, responses):
        """Helper method to add thread with proper formatting"""
        thread_id = f"running_{str(self.thread_counter).zfill(3)}"
        self.thread_counter += 1
        
        subreddit = self.subreddits.get(category, 'running')
        
        thread = {
            'thread_id': thread_id,
            'subreddit': subreddit,
            'title': title,
            'author': 'anonymous',
            'post_text': post,
            'score': random.randint(50, 120),
            'num_comments': len(responses),
            'created_utc': f"2024-{random.randint(1,12):02d}",
            'comments': []
        }
        
        for response in responses:
            comment = {
                'author': 'anonymous',
                'text': response,
                'score': random.randint(25, 95)
            }
            thread['comments'].append(comment)
        
        self.threads.append(thread)
    

    def generate_recovery_rest_threads(self):
        """Generate recovery and rest day threads"""
        
        threads = [
            {
                'subreddit': 'running',
                'title': 'How many rest days per week do I actually need?',
                'post': 'Currently running 4 days per week with 3 rest days. Friends say I should run more, internet says rest is crucial. What\'s the right amount of rest for recreational runners?',
                'responses': [
                    'For beginners: 3-4 run days, 3-4 rest days is perfect. Your body needs time to adapt. I ran 5-6 days as beginner and got injured constantly. Dropped to 4 run days and stayed healthy while still improving. Rest days are when your body actually gets stronger.',
                    'It depends on volume and intensity. Running easy 6 days per week at low mileage (20-25 mpw) is fine. But if doing hard workouts, you NEED 1-2 complete rest days. I run: Mon easy, Tue workout, Wed rest, Thu easy, Fri rest, Sat long run, Sun easy. Two rest days let me crush the quality days.',
                    'Minimum one complete rest day per week. I take two rest days (Wednesday and Sunday) even at 40 mpw. The rest days prevent overtraining and keep running fun. I tried running every day for a month - felt constantly tired, performance declined. Back to 5 days/week and PRs came back.',
                    'Active recovery counts as rest! I take 1 complete rest day (Thursday) and do active recovery Sunday (easy 3 miles or 30min bike). This gives my running muscles a break while maintaining movement. Better than being completely sedentary 2-3 days per week.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Active recovery vs complete rest - which is better?',
                'post': 'Heard conflicting advice about rest days. Should I do absolutely nothing, or do light activity like walking/yoga/cycling? What actually helps recovery?',
                'responses': [
                    'Active recovery promotes blood flow and faster healing. I do 20-30 min easy cycling or walking on rest days. Helps clear metabolic waste from hard workouts without adding running stress. Complete rest when truly exhausted or minor injury, active recovery otherwise.',
                    'Complete rest after hard races or when overtrained. Active recovery for normal training weeks. My rest day routine: 20min yoga flow focusing on hips and hamstrings. This maintains mobility and feels better than sitting all day. Listen to your body - some weeks need more rest than others.',
                    'I do complete rest Monday (after Sunday long run), active recovery Thursday (30min walk + stretching). The variety works better than same approach every rest day. Complete rest lets nervous system fully recover, active recovery keeps blood flowing to muscles.',
                    'Active recovery is underrated. Walking 2-3 miles on rest days helps my legs feel less stiff. Also do light strength training (bodyweight squats, planks) on rest days. As long as heart rate stays below 120 bpm, it aids recovery rather than impeding it.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Overtraining symptoms - how do you know when to back off?',
                'post': 'Feeling tired all the time lately. Resting heart rate is elevated, sleep quality poor, running feels harder than usual. Is this overtraining or just a bad week?',
                'responses': [
                    'Classic overtraining signs you described. Take 3-5 days COMPLETE rest. I ignored these symptoms once and ended up burned out for 2 months. Other signs: irritability, elevated resting HR (mine went from 52 to 62), decreased appetite, frequent colds. Your body is screaming for rest.',
                    'Elevated resting heart rate is the clearest signal. I track RHR every morning - if it\'s 5+ bpm above normal for 3+ days, I take rest day even if not scheduled. Also watch for: persistent muscle soreness, motivation loss, insomnia despite fatigue. Cut volume by 50% for a week.',
                    'Performance decline is key indicator. If easy pace feels hard, workouts are sluggish, and you\'re not recovering between runs - that\'s overtraining. I experienced this at 55 mpw with too much intensity. Took full week off, came back refreshed. Now I schedule recovery weeks every 4th week.',
                    'Mental/emotional symptoms matter too. Overtraining made me irritable, unmotivated, dreading runs I normally love. Physical signs: chronic fatigue, poor sleep, elevated RHR, frequent injuries. Solution: immediate rest week, reduce intensity, add recovery runs, prioritize sleep.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'When to take an unplanned rest day?',
                'post': 'Had workout scheduled today but legs feel heavy and I\'m exhausted. Should I push through or take unplanned rest day? Don\'t want to be lazy but also don\'t want to overtrain.',
                'responses': [
                    'Take the rest day. Missing ONE workout won\'t hurt training. Running while exhausted leads to injury or illness. I follow rule: if questioning whether to rest, the answer is yes. Your body is telling you something. Rest today, come back stronger tomorrow.',
                    'Try the 10-minute test: start running easy. If after 10 minutes you still feel terrible, stop and rest. Sometimes you just need to get moving. Other times your body truly needs rest. I use this test and about 50% of the time I feel better after warmup, 50% I turn around and rest.',
                    'Signs to take unplanned rest: unusual muscle soreness, elevated resting HR, poor sleep, feeling run-down, minor injury niggle. These are your body\'s signals. I took an unplanned rest day last week when RHR was 8 bpm high. Ran great two days later. Listen to your body.',
                    'One missed workout won\'t ruin training but injury will. Better to take unplanned rest and maintain the training cycle than push through, get injured, and miss 6 weeks. I\'ve learned this the hard way. Now I take guilt-free rest days when needed.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Sleep and running performance - how much do I really need?',
                'post': 'Getting 6-7 hours sleep most nights due to work. Is this enough for marathon training or do I really need 8+ hours? How much does sleep actually impact performance?',
                'responses': [
                    'Sleep is when adaptation happens. 6-7 hours might maintain fitness but won\'t optimize gains. I ran marathon on chronic 6hr sleep - finished but struggled. Next cycle prioritized 8 hours sleep - dropped 15 minutes off time with similar training. Sleep matters MORE than an extra run.',
                    'Aim for 8 hours minimum during heavy training. I track HRV and sleep - there\'s direct correlation. After 6hr nights, my HRV tanks and workouts suffer. After 8+ hours, HRV is high and I crush workouts. Sleep deprivation also increases injury risk and slows recovery.',
                    'Quality matters as much as quantity. I get 7.5 hours but it\'s deep quality sleep (good sleep hygiene, dark room, consistent schedule). This works better than 8 hours of interrupted sleep. Track how you feel - if constantly tired despite training, sleep is likely the issue.',
                    'During peak marathon training (55 mpw), I need 8-9 hours. During base building (30 mpw), 7-8 hours is fine. More training = more sleep needed. Also add 30min nap on long run days if possible. The nap accelerated my recovery significantly.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)
    
    def generate_running_form_threads(self):
        """Generate running form and cadence threads"""
        
        threads = [
            {
                'subreddit': 'running',
                'title': 'Proper running form - what should I actually focus on?',
                'post': 'Read so many conflicting things about running form. Lean forward? Stay upright? Land on forefoot? Midfoot? What actually matters for recreational runners?',
                'responses': [
                    'Focus on: 1) Slight forward lean from ankles not waist, 2) Land with foot under body not in front, 3) Quick cadence (170-180 spm), 4) Relaxed shoulders and arms. Don\'t overthink it. I spent months obsessing over form - minimal improvement. Focused on these 4 things and running felt smoother immediately.',
                    'The biggest thing: don\'t overstride. Landing with foot far in front of body causes injuries. Film yourself running - if your foot lands ahead of your knee, you\'re overstriding. Shorten stride, increase cadence. This one change eliminated my knee pain.',
                    'Arms matter more than people think. Arms should swing front-to-back (not across body), bent about 90 degrees, hands relaxed. I was crossing arms over midline - caused shoulder pain and reduced efficiency. Fixed arm swing and running became easier.',
                    'Keep it simple: stand tall, slight lean, quick light steps, land under body, relaxed upper body. Everyone\'s natural form is slightly different. Don\'t force "perfect" form - make small adjustments to reduce injury risk and improve efficiency.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Cadence - do I really need to hit 180 steps per minute?',
                'post': 'My natural cadence is 160-165 spm. Everyone says 180 is optimal. Do I really need to change? Will it improve my running?',
                'responses': [
                    '180 is a guideline not a rule. Taller runners naturally have lower cadence (165-175), shorter runners higher (180-190). I\'m 6\'2" and run 172-176 spm comfortably. Forcing 180 felt awkward. Find YOUR optimal cadence - generally 170+ is good for most people.',
                    'Increasing cadence from 160 to 175 fixed my shin splints. Lower cadence = longer stride = more impact per step. Higher cadence = shorter stride = reduced impact. You don\'t need exactly 180, but moving from 160 to 170-175 range typically helps.',
                    'I naturally ran 158 spm and got injured constantly. Gradually increased to 174 over 3 months (added 2 spm every 3 weeks). Injury rate dropped dramatically. The higher cadence reduced overstriding and impact forces. Don\'t change overnight - gradual adaptation is key.',
                    'Use metronome app to practice higher cadence on easy runs. I set metronome to 176 (my target) and matched footfalls. After 4 weeks it became natural. Now I run 174-178 depending on pace. The increased cadence made running feel lighter and reduced knee stress.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Foot strike - heel vs midfoot vs forefoot, does it matter?',
                'post': 'I heel strike. Read that midfoot or forefoot striking is better. Should I try to change my foot strike pattern?',
                'responses': [
                    'Most important: WHERE foot lands relative to body, not WHICH part hits first. Heel striking with foot under body is fine. Heel striking with foot way out front (overstriding) causes injury. I heel strike and run injury-free at 50 mpw. Focus on cadence and not overstriding.',
                    'I switched from heel to midfoot and regretted it. Developed calf and achilles issues. Switched back to natural heel strike (but increased cadence to reduce overstriding) and problems resolved. Unless you\'re injured from current strike, don\'t change it.',
                    'Midfoot striking happened naturally when I increased cadence and stopped overstriding. Didn\'t force the change - it emerged from better form. If you want to experiment, do it GRADUALLY over months, not weeks. Sudden changes cause injuries.',
                    'Elite marathoners use all three patterns. There\'s no "correct" strike. What matters: landing under your center of mass, quick ground contact time, not overstriding. Film yourself - if you\'re overstriding, increase cadence and shorten stride. The strike will optimize itself.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Running form drills - are they worth doing?',
                'post': 'See people doing high knees, butt kicks, and other drills before runs. Do these actually help or just waste time? Should I add them to my routine?',
                'responses': [
                    'Form drills improve neuromuscular coordination and running economy. I do 4-5 drills after warmup 2x per week: high knees, butt kicks, A-skips, B-skips, straight leg bounds. Each drill 30-40 meters, 2 sets. My running form improved noticeably - better knee drive, quicker turnover.',
                    'Drills are worth it if done correctly. Don\'t just go through motions - FOCUS on what each drill teaches. High knees = knee drive, butt kicks = quick hamstring recovery, A-skips = full running motion. I do 10 min of drills before speed workouts. Helps me feel springier and run with better form.',
                    'I was skeptical until I tried consistently. Added drills 3x per week for 8 weeks. Result: faster cadence naturally, better posture, more powerful stride. The drills train proper movement patterns. Now I do 5min of drills before every hard workout.',
                    'Start simple: high knees, butt kicks, skipping. Do after warmup, before main run. 2-3 drills, 2 sets each, 30 seconds per set. Don\'t overdo it - drills should activate muscles not fatigue them. Think of them as movement prep, not a workout.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)
    
    def generate_track_workout_threads(self):
        """Generate track workout and speed training threads"""
        
        threads = [
            {
                'subreddit': 'running',
                'title': 'Track etiquette for beginners - what are the rules?',
                'post': 'Want to start doing track workouts but intimidated. What lane should I use? Which direction? What if faster runners want to pass? Help!',
                'responses': [
                    'Basic track etiquette: 1) Inside lanes (1-2) for fast runners, outer lanes for slower, 2) Run counterclockwise, 3) Pass on the right, 4) Step to outer lane when resting between intervals. Most track users are friendly - don\'t be intimidated. Just follow these basics.',
                    'Lane 1 is for fastest runners or races. As recreational runner, use lanes 2-4. If someone faster approaches, drift to lane 3-4 to let them pass lane 1. Between intervals, step completely off track or to lane 8. Don\'t walk in lane 1 during recovery.',
                    'Announce when passing: "On your right!" or "Track!" Most important rule: don\'t wear headphones. You need to hear people approaching. Also: show up 10min before workout to jog warm-up lap, watch and learn from regulars, then jump in.',
                    'Every track has slightly different culture. First time: arrive early, observe for 10 minutes, see what others do. Generally: inside lanes fast, outside lanes slow, pass on right, stay alert. Track people are usually helpful if you ask questions.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Yasso 800s for marathon prediction - do they actually work?',
                'post': 'Heard about Yasso 800s predicting marathon time. Run 10x800m at goal marathon time? Sounds too simple. Does this actually work?',
                'responses': [
                    'Yasso 800s: run 10x800m in minutes:seconds that match your goal marathon hours:minutes. Example: for 3:30 marathon (3hr 30min), run 800s in 3:30 (3min 30sec). It\'s surprisingly accurate. I ran 10x800 in 3:25 pace, finished marathon in 3:27. Not perfect but close.',
                    'Worked for me within 5 minutes. Did 10x800 at 3:40 pace, ran marathon in 3:44. The workout is HARD - if you can complete 10 reps at target pace with 400m recovery, you\'re probably ready for that marathon time. Good fitness test 6-8 weeks before race.',
                    'It\'s a benchmark not a guarantee. I crushed Yasso 800s (10x800 at 3:15) but ran 3:25 marathon because I didn\'t fuel properly. The workout tests speed/VO2max but marathon is also about endurance, pacing, fueling. Use Yassos as ONE data point, not sole predictor.',
                    'Yassos are better indicator than a single race pace run because they test repeatability. Anyone can run one 800m hard. Running 10 at goal marathon pace tests if that pace is truly sustainable. I do Yassos 4 weeks before marathon as confidence check.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Fartlek training - how to structure it properly?',
                'post': 'Heard fartlek is "speed play" with random fast/slow segments. But how long should fast parts be? How much recovery? Is there actual structure or just run however?',
                'responses': [
                    'Fartlek has structure but it\'s flexible. Example session: 10min warmup, then 8-10 cycles of [2min hard, 2min easy], 10min cooldown. "Hard" is 5K-10K effort, "easy" is jog recovery. The beauty is adapting to terrain and feel - run hard up hill, recover down.',
                    'Classic fartlek: 1min hard, 1min easy x10. Or pyramid: 1min-2min-3min-4min-3min-2min-1min hard with equal recovery. Or landmark fartlek: sprint to next tree, jog to mailbox, hard to stop sign. The "play" element makes it less monotonous than track intervals.',
                    'I do unstructured fartlek on trails: surge for 30-90 seconds when I feel good, recover until breathing settles, repeat for 30-40 minutes. More fun than track work and builds similar fitness. The randomness teaches pace changes and mental toughness.',
                    'Structured fartlek for marathon training: 10min easy, then 5min at marathon pace / 2min easy x 4-5 reps. This builds ability to run goal pace when already tired. Fartlek sits between pure intervals and tempo - less rigid than track, harder than steady tempo.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Mile repeats vs 400m repeats - which is better for what?',
                'post': 'Training for half marathon. Should I do shorter fast intervals (400m-800m) or longer intervals (1-mile repeats)? What\'s the difference in training effect?',
                'responses': [
                    '400-800m intervals develop pure speed and VO2max. Mile repeats build lactate threshold and race-specific endurance. For half marathon, I do BOTH: 400m repeats early in cycle for speed, mile repeats closer to race for half-marathon-specific endurance. Each has a purpose.',
                    'Short intervals (400m) = speed and leg turnover. Long intervals (mile+) = sustained pace and mental toughness. I do 400s at 5K pace, miles at 10K-half marathon pace. The 400s make me faster, the mile repeats teach me to sustain that speed.',
                    'Mile repeats are more race-specific for half marathon. 6x1-mile at half marathon pace teaches your body the exact effort needed. 400m repeats are good base speed but less specific. I do 70% of speed work as mile repeats, 30% as 400-800m intervals.',
                    'Depends on your weakness. Struggling with speed? Do 400-800m reps. Need endurance at pace? Do mile repeats. I alternate weekly: Week 1 = 8x400m fast, Week 2 = 5x1 mile at HM pace, Week 3 = 6x800m at 10K pace. Variety prevents adaptation.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'When to add speed work to training plan?',
                'post': 'Beginner runner, been running 3 months consistently. When is it safe to add intervals/speed work? Or should I just keep running easy for now?',
                'responses': [
                    'Build aerobic base first. Minimum 6 months of consistent easy running before adding structured speed work. I added speed too early (month 2) and got injured. Restarted, did 8 months easy running, then gradually added tempo runs. Stayed healthy and improved faster.',
                    'General guideline: 6-12 months of base building, 20+ mpw consistently, no injuries or pain. Then add ONE speed session per week. Start with strides (6x20sec at fast pace after easy runs), progress to tempo runs, eventually track intervals. Don\'t rush it.',
                    'You can add strides now (short 15-20 second surges) but save structured intervals for 6+ months. Strides teach leg turnover without accumulating fatigue. I did 6x15sec strides 2x per week during base building - improved speed without injury risk.',
                    'Wait until easy runs feel comfortable and you can run 30+ minutes continuously. Then add fartlek (unstructured speed play) before formal track work. Fartlek is gentler introduction to speed. I did 6 months easy + 3 months fartlek + then track intervals.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)
    
    def generate_weight_loss_threads(self):
        """Generate running and weight loss threads"""
        
        threads = [
            {
                'subreddit': 'running',
                'title': 'Running for weight loss - does it actually work?',
                'post': 'Started running 3 months ago to lose weight. Running 4x per week, 15 miles total. Lost only 3 pounds. Am I doing something wrong? Expected more weight loss.',
                'responses': [
                    'Running helps but diet is 80% of weight loss. Running burns ~100 calories per mile. 15 miles = 1500 calories weekly = 0.4 lbs potential loss. But if you\'re eating more to compensate (common!), you won\'t lose weight. Track calories honestly - that\'s where weight loss happens.',
                    'Running makes you hungry! I gained weight when I started running because I overate thinking "I earned it." Once I tracked food and maintained slight deficit (300-500 cal/day), the weight came off. Running helps create deficit but you still need to monitor food intake.',
                    'Three pounds in three months while building running habit is success! You\'re likely building muscle and losing fat - scale doesn\'t show whole picture. Track measurements (waist, hips) and how clothes fit. I lost 2 lbs on scale but dropped 2 pants sizes.',
                    'Running + calorie deficit = weight loss. Running alone without diet changes won\'t do much. But running makes deficit easier: burn extra 300-400 cal/day from running + eat 300 fewer calories = 700 cal daily deficit = 1.5 lbs weekly loss. Combine both for results.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'How much should I eat when training for marathon?',
                'post': 'Training for first marathon, peak mileage 45 mpw. Not trying to lose weight but also don\'t want to gain. How do I balance fueling training without overeating?',
                'responses': [
                    'At 45 mpw you\'re burning ~4500 extra calories weekly (100 cal/mile). That\'s 640 cal/day. You need to eat more but not as much as you think. I added 400-500 cal/day during marathon training - enough to fuel but not excessive. Focus on nutrient-dense carbs, protein, healthy fats.',
                    'Listen to hunger cues. Your body will tell you when it needs fuel. I naturally ate more on long run days (extra 600-700 cal) and less on rest days. Weekly average was ~400 cal/day increase. Don\'t force food but don\'t ignore real hunger either.',
                    'Quality over quantity. I added: extra serving of oatmeal breakfast, banana pre-run, chocolate milk post-run, slightly larger dinner. That\'s about 500 cal/day increase. Maintained weight through 18-week marathon training. Avoid junk food "because I ran" - focus on whole foods.',
                    'Track loosely for a week to calibrate. I thought I was eating enough but was 600 cal/day deficit - felt constantly tired. Added post-run snack (banana + PB) and bigger lunch. Energy improved dramatically. Marathon training requires fuel - don\'t under-eat.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Running on calorie deficit - is it safe or counterproductive?',
                'post': 'Want to lose 15 pounds while training for half marathon. Is 500 calorie deficit per day safe? Will it hurt my running performance?',
                'responses': [
                    'Moderate deficit (300-500 cal) is fine if you have weight to lose. I lost 20 lbs during half marathon training with 400 cal deficit. Key: prioritize protein (0.8-1g per lb bodyweight), time carbs around runs, recovery is crucial. Performance might suffer slightly but manageable.',
                    'Huge deficit will wreck training. I tried 800 cal deficit while marathon training - constantly tired, workout quality tanked, got injured. Dropped to 300 cal deficit and maintained it - lost weight slowly but trained well. Be patient - aggressive cutting and hard training don\'t mix.',
                    'Focus on composition not just weight. Running burns fat preferentially when in moderate deficit. I stayed in 400 cal deficit, prioritized protein and sleep, lifted weights 2x week. Lost 12 lbs fat, maintained muscle, ran faster. Slower weight loss but better results.',
                    'Time your deficit carefully. Cut weight in base-building phase (easier running). Eat at maintenance during hard training blocks. I lose weight Jan-March doing easy miles, maintain April-June during race prep. This prevents compromising workout quality.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Body composition changes from running - what to expect?',
                'post': 'Been running 6 months, 25 mpw. Scale barely changed but I look leaner and clothes fit better. Is this normal? Why isn\'t scale moving more?',
                'responses': [
                    'Running builds lean muscle (especially legs, core) while burning fat. Muscle weighs more than fat. You\'re likely losing fat and gaining muscle = minimal scale change but better appearance. Measure waist, hips, take photos - these show progress scale misses.',
                    'I lost 8 lbs on scale but lost 3 inches on waist. Running changed my body composition significantly even without dramatic weight loss. Legs got more defined, core tightened, overall leaner look. Don\'t obsess over scale - track measurements and how you feel.',
                    'Everyone\'s different but common pattern: first 3-6 months = body composition changes, after 6+ months = scale weight may drop if in calorie deficit. I looked noticeably leaner after 4 months but only lost 5 lbs. After year of running: down 18 lbs total.',
                    'Running won\'t make you bulky but it will change your body. Legs get stronger/leaner, core tightens, posture improves. Some people lose significant weight, others maintain weight but look completely different. Both are success - don\'t let scale be only metric.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)
    
    def generate_treadmill_threads(self):
        """Generate treadmill vs outdoor running threads"""
        
        threads = [
            {
                'subreddit': 'running',
                'title': 'Treadmill training effectiveness - is it as good as outdoor?',
                'post': 'Winter is brutal here. Thinking about doing most training on treadmill. Will this hurt my race performance? Or is treadmill training equally effective?',
                'responses': [
                    'Treadmill is fine for fitness but slightly different than outdoor. Pro: controlled pace/effort, climate controlled, safer in bad weather. Con: no wind resistance, no terrain variation, mentally harder for some. I do 50/50 treadmill/outdoor in winter - stay fit without compromising safety.',
                    'Set treadmill to 1% incline to simulate outdoor effort. Treadmill at 0% is easier than outdoor because no wind resistance. At 1% incline, effort equals outdoor running. I trained for marathon 80% on treadmill (Canadian winter) and hit goal time. It works.',
                    'Some workouts are better on treadmill: tempo runs (easy to hold exact pace), interval training (precise pacing). Long runs are mentally brutal on treadmill though. I do speed work on treadmill, long runs outside (even in cold). Best of both worlds.',
                    'Biggest issue is mental, not physical. Treadmill miles count just like outdoor miles for fitness. But staring at wall for 90 minutes is harder than running through neighborhoods. Watch shows/movies, listen to podcasts, vary speed/incline to stay engaged.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Treadmill pace conversion - why does outdoor feel harder?',
                'post': 'Run 9:00/mile easy on treadmill but struggle to maintain 9:30 outside. Am I doing something wrong? Should treadmill be set differently?',
                'responses': [
                    'Set treadmill to 1% incline minimum. Treadmill at 0% is significantly easier than outdoor - no wind resistance, no terrain variation, belt assists leg turnover slightly. At 1% incline, my treadmill and outdoor paces match exactly. Try this and outdoor won\'t feel as hard.',
                    'Outdoor has variables treadmill doesn\'t: wind, temperature, terrain changes, stopping at lights. All of these add difficulty. My treadmill pace is 15-20 sec/mile faster than outdoor for same effort. This is normal. Don\'t compare times directly - compare effort level.',
                    'Also: treadmill gives instant feedback so pacing is easier. Outdoor you have to feel the pace. I can nail 8:30 pace on treadmill perfectly but waver 8:15-8:45 outside. With practice, outdoor pacing improves. Use treadmill to learn what different paces feel like.',
                    'Some people find outdoor easier, others find treadmill easier. I prefer treadmill for consistent pace, hate it for long runs (boring). Friend prefers outdoor (interesting scenery), struggles on treadmill (monotonous). Both are valid - use what works for you.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Training for marathon on treadmill - will race day be okay?',
                'post': 'Did 80% of marathon training on treadmill due to weather. Race is in 3 weeks. Worried outdoor race will feel completely different. Should I have done more outside?',
                'responses': [
                    'Do your last 2-3 long runs outside if possible. This re-acclimates you to outdoor running specifics: pacing without treadmill feedback, terrain variation, wind. I trained mostly on treadmill then did final 3 long runs outside - race day felt fine. The fitness translates.',
                    'I ran entire marathon training cycle on treadmill (injury paranoia on icy roads). Race day was fine - finished 5 minutes slower than goal but that was pacing error not fitness. The treadmill built the aerobic engine. Just practice outdoor running final 2-3 weeks.',
                    'Treadmill fitness is real fitness. But race-day pace judgment comes from outdoor practice. Do at least a few outdoor runs at goal marathon pace before race. This calibrates what race pace feels like without treadmill display telling you. I did 3x outdoor MP runs before race - helped immensely.',
                    'Worst case: outdoor race feels slightly harder than expected and you adjust pace accordingly. Best case: all your treadmill work paid off and outdoor feels great. Either way, the base fitness is there. Don\'t panic - treadmill marathoners succeed all the time.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Tips for transitioning from treadmill to outdoor running?',
                'post': 'Ran exclusively on treadmill all winter. Spring is here, want to move outside. How do I transition without getting injured or feeling terrible?',
                'responses': [
                    'Transition gradually. Week 1: 75% treadmill, 25% outdoor. Week 2: 50/50. Week 3: 25% treadmill, 75% outdoor. Week 4: all outdoor. This gives muscles/tendons time to adapt to different surface and impact patterns. I tried switching cold turkey - shins were wrecked.',
                    'Expect outdoor to feel harder initially. Run 30-45 sec/mile slower than treadmill pace for first few weeks. Your body needs time to adjust to: wind resistance, terrain changes, self-pacing. After 3-4 weeks, outdoor will feel normal and you can return to usual paces.',
                    'Start with shorter outdoor runs. If you run 60min on treadmill, start with 30-40min outside. Build outdoor distance gradually while decreasing treadmill volume. Also: softer surfaces (trail, grass) for first few outdoor runs reduces impact shock.',
                    'Common issues transitioning: shin splints, calf soreness, blisters (from different shoe flex pattern). Prevent: gradual transition, proper shoes, shorter initial runs, stretch calves more. I got gnarly calf DOMS my first week outside - next year I transitioned slower.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)

        
    def generate_trail_running_threads(self):
        """Generate trail running threads"""
        
        threads = [
            {
                'subreddit': 'running',
                'title': 'Road to trail transition - what changes?',
                'post': 'Been road running for 2 years. Want to try trail running. What should I expect? Do I need different training or can I just run on trails instead of roads?',
                'responses': [
                    'Start conservatively - trail miles are harder than road miles. Same effort will be 30-60 sec/mile slower on trails due to terrain. I transitioned by replacing one road run per week with trail run. After 6 weeks, felt comfortable. Trails work stabilizer muscles more, so expect some soreness initially.',
                    'Biggest difference: constantly changing terrain requires focus. Can\'t zone out like on roads. Ankle strength matters - trails have roots, rocks, uneven ground. I twisted my ankle twice first month (not paying attention). Now I\'m hyper-focused on foot placement. It\'s a different skill.',
                    'Technical trails are totally different from flat roads. Steep climbs = power hiking, steep descents = controlled falling. I train hills specifically for trails. Also: trail shoes with aggressive tread help immensely on loose dirt, mud, rocks. Road shoes work but less grip.',
                    'Pace doesn\'t matter on trails - effort matters. I run 8:00/mile on roads, 9:30-10:30 on trails for same effort. Don\'t chase pace on trails. Focus on time on feet and elevation gain. My "easy" trail run is often harder workout than road tempo run.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Trail running shoes vs road shoes - do I really need trail-specific?',
                'post': 'Have good road shoes. Do I need to buy trail shoes or can I just run trails in my current shoes?',
                'responses': [
                    'Depends on trail type. Smooth dirt paths = road shoes fine. Rocky, rooty, muddy technical trails = trail shoes essential. Trail shoes have: aggressive tread for traction, stiffer plate for rock protection, beefier construction. I tried trails in road shoes - slipped constantly and bruised my feet.',
                    'I ran trails in road shoes for first 6 months. Worked okay on easy trails but sketchy on technical terrain. Bought trail shoes and difference was night/day on descents and mud. Better traction = more confidence = faster, safer running. Worth the investment if you trail run regularly.',
                    'Trail shoes aren\'t just about tread. The rock plate protects your feet from sharp rocks and roots. I bruised the bottom of my foot on a pointed rock wearing road shoes. Trail shoes have prevented similar injuries since. Also: trail shoes drain water better when crossing streams.',
                    'Start with road shoes on mellow trails to see if you like trail running. If you get hooked, invest in trail shoes. I ran 50+ trail miles in road shoes before committing. Now I have dedicated trail shoes - more durable, better grip, more protection. No regrets.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Downhill trail running technique - how to not die?',
                'post': 'Love trail running but terrified of steep downhills. Feel like I\'m going to fall. How do experienced trail runners bomb downhills so fast?',
                'responses': [
                    'Lean forward slightly, take short quick steps, land on forefoot, keep eyes 10-15 feet ahead (not at your feet). Don\'t brake with your heels - let gravity work. I was terrified at first, now I love descents. Practice on mellower hills first, build confidence gradually.',
                    'Relax and trust your feet. Tension makes you slow and more likely to fall. I imagine "floating" down the hill with quick light steps. Arms out for balance. Look ahead to plan your line. The faster you go (within reason), the easier it is - momentum helps.',
                    'Start slow and build speed gradually. I walked steep descents for first month, then shuffle-jogged, now I can run them confidently. Core strength and ankle stability matter - do single-leg balance exercises. Strong ankles prevent rolls on uneven terrain.',
                    'Practice on the same descent repeatedly. Pick a technical downhill, run it weekly. You\'ll learn where rocks are, best lines, develop muscle memory. I have a 400m descent I run every Saturday - went from 8min to 3min over 3 months as technique improved.',
                ]
            },
            {
                'subreddit': 'ultrarunning',
                'title': 'First trail race preparation - different from road race?',
                'post': 'Signed up for 10-mile trail race. Done several road 10Ks. What\'s different about preparing for trail race?',
                'responses': [
                    'Know the course elevation profile. 10 miles with 2000ft gain is completely different than flat 10 miles. Train on similar terrain if possible. I did road-flat training for hilly trail race - suffered badly. Second trail race I trained on hills - much better experience.',
                    'Practice with gear you\'ll use: handheld water bottle or vest, trail shoes, maybe poles if steep. Also practice eating while moving on technical terrain. Aid stations may be farther apart than road races. I ran out of water at mile 7 of 10-mile trail race - miserable.',
                    'Expect it to take 20-40% longer than road equivalent. My 10K road time is 48min, 10K trail time is 62min (same effort). Don\'t go out too fast chasing road pace. Trail races are about terrain management and sustained effort, not clock time.',
                    'Start conservatively. Trail racing is different - uneven footing, climbs, descents. Easy to blow up early. My first trail race I went out at road pace, died at mile 6. Second trail race I focused on even effort not pace - negative split and felt great. Patience wins on trails.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)
    
    def generate_running_streaks_threads(self):
        """Generate running streaks and consistency threads"""
        
        threads = [
            {
                'subreddit': 'running',
                'title': 'Running streak - is running every day healthy or harmful?',
                'post': 'Considering starting a running streak (run at least 1 mile every day). Is this good for consistency or recipe for injury?',
                'responses': [
                    'Running streaks work for some, disaster for others. I did 100-day streak: kept most runs easy (truly easy), listened to body religiously, foam rolled daily. Stayed healthy. Friend tried same thing, injured by day 30. Know yourself - if injury-prone, streaks are risky.',
                    'The "1 mile minimum" rule makes streaks doable. I do streak but many days are just 1-2 recovery miles at 10:30 pace. This maintains habit without accumulating fatigue. The flexibility to go super easy on tired days is key. True rest days still better for most people though.',
                    'I ran 365-day streak. Pros: built incredible discipline, never missed runs, base fitness skyrocketed. Cons: burned out mentally, small niggles became injuries because I didn\'t rest, lost flexibility in training. Would I do it again? No. But learned a lot about consistency.',
                    'Alternative to streak: "run more days than you don\'t" approach. Aim for 4-5 days per week but allow rest when needed. This builds consistency without rigid daily requirement. I\'m on week 47 of running 5+ days weekly - more sustainable than streak for me.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Maintaining running consistency - how to never miss runs?',
                'post': 'I\'ll run consistently for 3 weeks then miss a week, restart, same cycle. How do I build actual consistency?',
                'responses': [
                    'Schedule runs like appointments. I run Mon/Wed/Fri/Sat at 6am - it\'s in my calendar, non-negotiable unless truly sick. Treating runs as appointments not "when I feel like it" changed everything. Also: lay out running clothes night before so there\'s no morning decision.',
                    'Start ridiculously easy. Don\'t aim for 5 days per week immediately - start with 3 days, nail it for a month, then add 4th day. I failed at consistency trying to do too much. Dropped to 3x per week for 8 weeks, built habit, then scaled up. Now running 5-6x weekly for 18 months.',
                    'Find accountability. I joined running group that meets Tuesday/Thursday mornings. Knowing people expect me = I show up even when unmotivated. Also track runs in calendar - seeing streak of checkmarks is motivating. Don\'t want to break the chain.',
                    'Remove barriers. I run at lunch from office (shower at gym there). This eliminates morning wake-up excuse and weather excuse. Figure out what stops you from running and systematically eliminate those obstacles. For me it was: too cold in morning, too dark after work. Lunch running solved both.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Coming back after time off - how to restart safely?',
                'post': 'Took 2 months off running (injury). Finally cleared to run. How do I start back without re-injuring myself?',
                'responses': [
                    'Start at 50% of pre-injury mileage and volume. If you were running 30 mpw, restart at 15 mpw. I came back too fast after 6 weeks off - re-injured within 2 weeks. Second comeback I started conservative (40% volume), built slowly (5% per week), stayed healthy.',
                    'Run/walk intervals for first 2 weeks. Example: 2min run, 1min walk x 10. This eases body back into running without shock. I did run/walk for 2 weeks, then continuous easy running week 3-4, added tempo runs week 5-6, back to full training week 8. Patient progression works.',
                    'Expect to feel slow and out of shape - that\'s normal. Your aerobic fitness declines faster than you think. My easy pace dropped from 9:00 to 10:15 after 8 weeks off. Took 6 weeks to return to normal pace. Don\'t chase old paces immediately - let fitness rebuild naturally.',
                    'Focus on consistency over intensity for first month. Run 3-4x per week, all easy pace, building duration gradually. No speed work, no races. I rushed back into racing after injury - bombed the race and felt discouraged. Be patient - fitness returns faster second time.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Motivation during training plateau - how to push through?',
                'post': 'Been running 6 months, not seeing improvements anymore. Stuck at same pace, same distance. Losing motivation. How do I get past this plateau?',
                'responses': [
                    'Plateaus are normal - your body adapted to current training. Solution: change the stimulus. Add a speed workout, run different routes, try trail running, join a race. I plateaued at 30 mpw, added one tempo run per week, broke through immediately. New stimulus = new adaptation.',
                    'Set a new goal. I plateaued in half marathon training, got bored, signed up for trail 10K. The new challenge re-ignited motivation. Different goal = different training = renewed interest. Also: goals don\'t have to be speed - try running every street in your city, longest continuous run, etc.',
                    'Sometimes you need to back off, not push harder. Plateau can mean you\'re overtrained. I took a down week (50% volume, all easy) and came back feeling fresh. The rest allowed supercompensation. PRs came after backing off, not grinding harder.',
                    'Find a running group or partner. Solo running gets stale. I joined a Tuesday morning group - the social aspect made running fun again. Also: they pushed me on workouts I would\'ve skipped alone. Community brings accountability and enjoyment back.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)
    
    def generate_hydration_gear_threads(self):
        """Generate hydration gear and strategies threads"""
        
        threads = [
            {
                'subreddit': 'running',
                'title': 'Handheld vs hydration vest vs belt - what works best?',
                'post': 'Long runs are getting longer. Need to carry water. Overwhelmed by options: handheld bottle, hydration vest, belt. What do experienced runners prefer?',
                'responses': [
                    'Handheld for runs under 90min. Vest for runs over 2 hours or trails. Belt never worked for me (bounces). I use 16oz handheld for runs up to 13 miles, switch to vest with two 500ml bottles for longer. Vest also carries gels, phone, keys - super convenient.',
                    'Personal preference varies wildly. I hate handhelds (throws off arm swing). Love hydration belt with two 8oz bottles - doesn\'t bounce if fitted correctly. Friend hates belts, loves handheld. Try different options on training runs. What works for me might not work for you.',
                    'Hydration vest is ultimate for long runs/ultras but overkill for casual long runs. I use vest for 18+ mile runs and races. It\'s like wearing a backpack - carries water, nutrition, layers, phone. Takes getting used to but game-changer for self-supported long runs.',
                    'Start with handheld - cheapest option to test if you even need water. I ran 2 years without any water (loops past home to refill). Eventually bought handheld for 16+ milers. If you do lots of long runs, invest in vest. Build up to bigger purchases.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Hydration vest recommendations for marathon training?',
                'post': 'Training for first marathon. Long runs are 18+ miles. Want to buy hydration vest. What features matter? Any brands/models you recommend?',
                'responses': [
                    'Look for: adjustable straps (no bounce), front pockets for gels/phone, soft flasks (better than hard bottles), breathable back panel. I use Salomon ADV Skin 5 - holds 1L water, tons of pockets, comfortable for hours. Worth the $120. Also consider: Nathan, Ultimate Direction, CamelBak.',
                    'Size matters - get it fitted correctly. Vest should be snug (no bouncing) but not restrictive. I ordered wrong size first time - chafed horribly. Returned for smaller size, perfect fit. Try in store if possible, or order from place with good return policy.',
                    'Soft flasks vs bladder debate: Soft flasks easier to refill and clean. Bladder holds more water. I prefer soft flasks (two 500ml) - can refill one at a time, keeps weight balanced. Bladders work great for some people though. Personal preference.',
                    'Budget option: $40-60 vest from Amazon works fine for marathon training. Don\'t need $150 ultra vest unless doing serious trail miles. I trained for 3 marathons with basic $50 vest - adequate. Upgraded to fancy vest for ultras but basic one served me well.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Electrolyte supplements - Nuun, LMNT, salt tabs, what works?',
                'post': 'Hearing a lot about electrolytes for long runs. Do I really need them or is water enough? If needed, what product works best?',
                'responses': [
                    'For runs under 90min, water is fine. Over 90min or hot weather, electrolytes help. I use Nuun tabs (drop in water bottle) - tastes decent, prevents cramping. Also cheaper than Gatorade. Alternative: salt tabs (SaltStick caps) if you don\'t want flavored drink.',
                    'LMNT is popular but expensive ($45 for 30 packets). Higher sodium than Nuun. I use it for races and long runs over 2 hours. For regular training runs I use Nuun (cheaper). Both work - LMNT tastes saltier, some people love it, others hate it. Try sample packets first.',
                    'Salt tabs are concentrated electrolytes in pill form. I take one SaltStick cap every hour on long hot runs. Cheaper than drink mixes, no flavor. But some people can\'t handle pills while running. I alternate: Nuun in bottles + salt tabs for extra sodium on hot days.',
                    'Make your own: 1/4 tsp salt + squeeze of lemon + water. Basically free electrolyte drink. Tastes terrible but works. I did this for years before trying commercial products. Now I use Nuun for convenience but homemade version works if you\'re on budget.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)
    
    def generate_shoe_rotation_threads(self):
        """Generate shoe rotation threads"""
        
        threads = [
            {
                'subreddit': 'running',
                'title': 'Benefits of rotating multiple pairs of shoes?',
                'post': 'Running in same shoes every run. Friend says I should rotate between 2-3 pairs. Is this marketing hype or actual benefits?',
                'responses': [
                    'Rotating shoes has real benefits: 1) Shoes need 24-48hr to decompress foam after runs, 2) Varying shoes = varying stress patterns = less overuse injury risk, 3) Extends total lifespan of shoes. I rotate 3 pairs - each lasts 500+ miles vs 350 when I ran in one pair.',
                    'I was skeptical until I tried. Ran in single pair for years. Started rotating two pairs (Brooks Ghost for easy runs, Nike Pegasus for workouts). Injury rate dropped noticeably. Different shoes load muscles differently - rotation prevents repetitive stress injuries.',
                    'It\'s not essential but helpful. Minimum rotate 2 pairs if running 5+ days per week. The foam needs recovery time just like your legs. I run Mon/Wed/Fri in one pair, Tue/Thu/Sat in another, Sunday long run alternates. Simple system that works.',
                    'From practical standpoint: having 2+ pairs means you\'re never stuck with wet shoes. Rain run Monday? Grab dry pair Tuesday. Also useful when transitioning to new shoes - rotate old and new for 2 weeks to break in gradually. Multiple pairs = flexibility.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Speed shoes vs daily trainers - do I need different shoes for workouts?',
                'post': 'Currently run everything in same shoes (Brooks Ghost). Should I have separate racing/speed shoes or is one pair fine?',
                'responses': [
                    'One pair is fine for most runners. Separate speed shoes are luxury not necessity. That said: I added Nike Tempo Next% for workouts and races - the lighter, more responsive shoe made intervals feel easier and shaved 10sec/mile off race pace. Worth it if serious about PRs.',
                    'Daily trainers for easy runs/long runs, speed shoes for workouts/races. My rotation: Hoka Clifton (cushioned, daily miles), Nike Pegasus (versatile, tempo runs), Nike Vaporfly (carbon-plated, races only). Each shoe has purpose. But I ran fine for years in single model.',
                    'Carbon-plated shoes are game-changer for racing. I ran marathon in regular shoes (3:28), next marathon in Vaporfly (3:18) with similar training. The 10min difference wasn\'t ALL shoe but the springy feel definitely helped. For workouts I use lighter trainers, save carbon shoes for races.',
                    'Cost-benefit analysis: speed shoes cost $180-250. If shaving 5-10sec/mile off race pace matters to you, buy them. If you\'re recreational runner just trying to stay fit, regular trainers are fine. I raced in daily trainers for 3 years before investing in speed shoes.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Carbon-plated shoes - worth the hype and price?',
                'post': 'Carbon-plated shoes (Vaporfly, Alphafly, etc) cost $250+. Are they actually worth it or just marketing?',
                'responses': [
                    'They work but not magic. Studies show 4-5% efficiency improvement. For me that translated to 8-10min faster marathon. But: they only help if you\'re already running efficiently. Won\'t turn 5-hour marathoner into 4-hour marathoner. They amplify existing fitness.',
                    'I bought Vaporfly for marathon - definitely felt springier and helped maintain pace in late miles. But expensive and low durability (250 miles max). I save them for goal races, train in regular shoes. Worth it for A races, overkill for weekly long runs.',
                    'Unpopular opinion: they\'re not worth it for recreational runners. I ran 3:15 marathon in Vaporfly, 3:21 in regular trainers (Pegasus) with similar fitness. The 6min difference = $250 shoe. If you\'re chasing BQ or serious PR, sure. Otherwise save your money.',
                    'The psychological boost might be worth it. Wearing $250 racing shoes makes me FEEL faster which might actually make me race better. Placebo effect is real. That said, the carbon plate and foam tech do provide measurable benefits. They work, but expensive.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Breaking in new running shoes - how long does it take?',
                'post': 'Bought new shoes (same model I always wear). Should I break them in gradually or can I jump straight to normal mileage?',
                'responses': [
                    'Even same model needs break-in. Foam is stiffer in new shoes. I rotate old and new shoes for 2-3 weeks: easy run in new shoes, hard workout in old familiar shoes. This breaks in new shoes gradually without risking blister or injury on key workouts.',
                    'Modern running shoes need minimal break-in unlike old stiff shoes. I run easy 3-4 miles first time in new shoes to check for hot spots. If comfortable, I use them for everything. Had maybe 2-3 shoes in 10 years that required longer break-in. Most are good immediately.',
                    'Never race in brand new shoes - recipe for blisters. Buy new shoes 4-6 weeks before goal race. Get 30-50 break-in miles before racing. I made mistake of wearing new shoes for half marathon - blisters at mile 8 ruined my race. Now I always break in properly.',
                    'Watch for: unusual pressure points, heel slipping, toe jamming. These should resolve after 10-20 miles. If not, shoes might be wrong size/model. I had shoes that never felt right after 50 miles - returned them. Good shoes feel comfortable by mile 20.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)
    
    def generate_running_groups_threads(self):
        """Generate running groups and partners threads"""
        
        threads = [
            {
                'subreddit': 'running',
                'title': 'How to find local running groups?',
                'post': 'Want to run with others but don\'t know where to find groups. How do I meet other runners in my area?',
                'responses': [
                    'Check local running stores - most host free weekly group runs. Mine does Tuesday evening 5K fun run and Saturday morning long run. Also: search Facebook for "[Your City] runners", check Strava clubs, look at Meetup.com. Running communities exist everywhere.',
                    'Parkrun if available in your area - free weekly 5K every Saturday morning. Super welcoming to all abilities. I found my running crew at parkrun. Also: join Strava, follow local runners, they often post about group runs. Instagram hashtags like #[YourCity]Running work too.',
                    'Running clubs exist at all levels: casual social groups, competitive race teams, beginners-only groups. I joined casual club through running store - zero pressure, just show up and run. Made great friends. Don\'t be intimidated - every group welcomes new members.',
                    'Start your own! I posted on neighborhood Facebook: "Anyone want to run Tuesday mornings?" Got 3 responses. Now we\'re a regular group of 6-8 runners. Sometimes creating what you\'re looking for is easier than finding existing group.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Running with partner vs solo - pros and cons?',
                'post': 'Friend wants to start running together. I currently run alone and like it. What are advantages/disadvantages of partner running?',
                'responses': [
                    'Pros: accountability (harder to skip), safety (especially early morning/evening), time passes faster, pushes you on hard days. Cons: less flexible schedule, compromise on pace, can\'t zone out. I do both: partner for tempo runs Tuesday/Thursday, solo for easy runs and long run.',
                    'Partner running is great when paces match. If not, it\'s frustrating for both. My easy pace is 9:30, friend\'s is 10:30. Running together means I\'m going too easy or he\'s pushing too hard. We run separately now, meet for coffee after. Friendship intact, training optimal.',
                    'I was solo runner for 3 years, joined group this year. Revelation! Running became social activity not just exercise. Accountability is huge - I show up Tuesday mornings when I\'d normally skip. Speed improved from running with faster people. Zero regrets joining.',
                    'Having both options is ideal. I run with group twice weekly (structure, social), run solo 3-4 times weekly (flexibility, meditation time). The variety keeps running fresh. All solo = lonely, all group = exhausting. Balance works best.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Pace matching issues when running with others?',
                'post': 'Joined running group but struggle to keep up. They say they\'re running "easy" but it\'s tempo pace for me. Should I keep trying or find different group?',
                'responses': [
                    'Find a group that matches YOUR easy pace. Running with faster group means you\'re constantly working too hard on easy days. This leads to burnout and injury. Look for beginner-focused groups, or ask if current group has different pace options. Good groups accommodate all paces.',
                    'I had same issue. Group\'s "easy 9:00 pace" was my tempo effort. Tried for month, was constantly exhausted. Found slower group (10:00 easy pace) and training improved. No shame in finding appropriate pace group. Running with right people is key.',
                    'Some groups do "show up" runs where everyone starts together then naturally separates by pace. Fast people go ahead, slower people drop back, everyone regroups at end. This works better than forced pace matching. Ask if your group does this format.',
                    'Alternative: find one person in group who runs your pace. Even if you split off from main group, you still have accountability and company. I run with subgroup of 3 people who match my pace while main group of 15 goes faster. Works perfectly.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)
    
    def generate_pre_run_routine_threads(self):
        """Generate pre-run routine threads"""
        
        threads = [
            {
                'subreddit': 'running',
                'title': 'Dynamic warmup routines - necessary or waste of time?',
                'post': 'Should I do dynamic stretches before running or just start running easy? What actually helps prevent injury?',
                'responses': [
                    'Dynamic warmup helps for hard workouts, optional for easy runs. Before speed work I do: leg swings, walking lunges, high knees, butt kicks, 5min easy jog. Takes 10 minutes total. This primes muscles and prevents pulling something on first hard interval.',
                    'For easy runs I just start running slowly and gradually speed up to easy pace over first mile. That\'s my warmup. For races and workouts I add 5min of dynamic drills: leg swings, arm circles, walking lunges. The drills activate muscles and improve range of motion.',
                    'Formal warmup isn\'t necessary unless doing speed work. But some activation helps. I do quick routine before every run: 10 leg swings each leg, 10 walking lunges, 10 arm circles. Takes 2 minutes, makes first mile feel smoother. Habit more than necessity.',
                    'I never warmed up and got injured constantly. Started doing 5min dynamic routine before every run and injuries stopped. My routine: leg swings, hip circles, walking lunges with twist, inchworms. The movement primes body for running stress.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'When to eat before running - timing advice?',
                'post': 'Should I eat before morning runs? If yes, how long before? Keep hearing conflicting advice about running fasted vs fueled.',
                'responses': [
                    'Depends on run length and personal tolerance. Runs under 60min: I go fasted (just coffee). Runs 60-90min: banana 30min before. Runs over 90min: bagel + peanut butter 90min before. Test different approaches on training runs - everyone\'s stomach is different.',
                    'I run better fasted for easy runs (under 90min). Something about empty stomach feels lighter. For workouts and long runs I eat small snack (banana, toast) 45-60min before. The carbs help performance on harder efforts. Easy runs I prefer fasted.',
                    'Can\'t run fasted - get dizzy and weak. I eat small breakfast (toast + jam) 60min before every run. Works for my body. Friend runs 2 hours fasted no problem. It\'s very individual. Experiment to find what works for YOUR digestive system.',
                    'Morning runs: coffee + banana 30min before. Afternoon runs: nothing (3+ hours since lunch). The coffee wakes me up and banana prevents bonking without causing GI issues. Find your formula through trial and error on training runs.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Morning vs evening running - which is better?',
                'post': 'Can only run either early morning (6am) or after work (6pm). Which time is better for performance and consistency?',
                'responses': [
                    'Morning pros: done before day gets busy, cooler temps, quiet streets. Cons: harder to wake up, body is stiff, need time to warm up. Evening pros: fully awake, body is warm. Cons: hot temps, tired from work, easy to skip. I prefer morning for consistency - gets done no matter what.',
                    'Performance-wise: afternoon/evening is optimal (body temp peaks, muscles are warm). But consistency-wise: morning is better (fewer excuses to skip). I run mornings despite evening runs feeling easier. The habit of morning running is more valuable than slightly better evening performance.',
                    'I tried both. Morning running made me consistent but performance suffered. Evening running felt better physically but I skipped often (work happy hours, fatigue, etc). Now I run mornings Mon/Wed/Fri (consistency) and Tuesday evening workout (performance). Best of both.',
                    'Listen to your body\'s rhythm. I\'m night owl - 6am runs feel terrible. I run 7pm and love it. Friend is morning person - 6am runs are her favorite. Match running schedule to your natural energy patterns. Consistency comes from working WITH your body, not against it.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Pre-run bathroom strategy - the struggle is real',
                'post': 'TMI but I always need to poop mid-run. How do experienced runners handle this? Any tricks to "go" before leaving house?',
                'responses': [
                    'Coffee 30-45min before run = nature\'s laxative. Works for 80% of runners. I drink coffee, wait 30min, go to bathroom, then run. Haven\'t had mid-run emergency since adopting this routine. Also avoid heavy breakfast or dairy before runs.',
                    'Wake up earlier. I need 90min from waking up to running to ensure everything... processes. I wake at 5:30am, drink coffee, eat small snack, bathroom time, run at 7am. The extra time lets my GI system wake up properly. Rushing never works.',
                    'On long runs I plan routes past public bathrooms (park, gas station) just in case. Also: avoid high-fiber foods day before long run, don\'t try new foods before runs, learn your body\'s patterns. I can run mornings fine but afternoon runs always cause issues.',
                    'Imodium before races (but not training runs). Controversial but many runners do this. Slows digestion temporarily. I use it for goal races only where I can\'t risk bathroom issues. For training runs I just accept occasional emergencies and plan routes accordingly.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)
    
    def generate_post_run_recovery_threads(self):
        """Generate post-run recovery threads"""
        
        threads = [
            {
                'subreddit': 'running',
                'title': 'Post-run stretching routine - what actually helps?',
                'post': 'Should I stretch immediately after runs? How long? Which stretches are most important for runners?',
                'responses': [
                    'I do 5-10min of static stretching after EVERY run: hamstrings, quads, calves, hip flexors, glutes. Hold each 30-60 seconds. Since starting this routine my injury rate dropped significantly. Key is consistency - even after easy runs, I stretch.',
                    'Stretch while muscles are warm. I walk 5min after finishing run, then stretch. Focus on: standing quad stretch, seated hamstring stretch, calf stretch against wall, pigeon pose for hips, figure-4 for glutes. These five hit all major running muscles.',
                    'Hot take: dynamic stretching before runs matters more than static stretching after. I do brief dynamic warmup before, skip stretching after (just walk to cool down). Haven\'t had issues. Static stretching is overrated unless you\'re naturally inflexible.',
                    'I stretch thoroughly 2x per week (Sunday after long run, Wednesday recovery day) rather than briefly every day. 20-30min full routine covering everything. This deep stretching session maintains flexibility without needing to stretch after every single run.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Foam rolling - does it actually help recovery?',
                'post': 'See people foam rolling religiously. Is this scientifically proven to help or bro science?',
                'responses': [
                    'Foam rolling helps with muscle soreness and perceived recovery. Scientific evidence is mixed on actual performance benefits but if it feels good and helps you recover mentally, that matters. I roll IT bands, quads, calves 10min daily - whether it\'s placebo or real, I feel better.',
                    'I was skeptical until I tried consistently. Rolled after runs for 30 days - noticed less muscle tightness and better mobility. Now I roll 10-15min daily: IT band, quads, calves, glutes, hamstrings. Focusing on IT band eliminated my knee pain. Real benefits for me.',
                    'It\'s myofascial release - breaks up adhesions and increases blood flow. Won\'t make you faster but helps with recovery and injury prevention. I had chronic tight calves, foam rolling before bed fixed it. Game-changer for maintaining training volume.',
                    'Don\'t overdo it - rolling too aggressively can cause more damage. Moderate pressure, 30-60sec per muscle group, focus on tight areas. I over-rolled once (too hard, too long) and was sore for 3 days. Gentle consistent rolling beats aggressive occasional rolling.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Ice baths for recovery - worth the suffering?',
                'post': 'Heard ice baths help recovery. Are they actually beneficial or old-school myth? Can\'t imagine voluntarily sitting in ice water.',
                'responses': [
                    'Ice baths reduce inflammation and soreness after very hard efforts (races, brutal workouts). I only ice bath after marathons or 20-mile runs - not necessary for normal training. 10-15min in cold water, keeps inflammation down. But research is mixed on actual benefits.',
                    'I tried ice baths religiously for 3 months - didn\'t notice any difference in recovery. Now I just take regular shower. Save ice baths for major races if you believe they help psychologically. For training, not worth the discomfort in my experience.',
                    'Cold showers are compromise - easier than ice bath, some benefits. I do 2-3min cold shower after hard workouts and long runs. Reduces soreness without full ice bath commitment. Actually kind of enjoy it now - refreshing after hot sweaty run.',
                    'Pro-level recovery = ice bath. But for recreational runners it\'s overkill. Focus on sleep, nutrition, easy days truly easy, foam rolling. These basic recovery methods matter way more than ice baths. Ice baths are 1% improvement when you\'ve optimized everything else.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Compression gear - does it actually aid recovery?',
                'post': 'Worth buying compression socks/tights for recovery? Or just marketing hype?',
                'responses': [
                    'Compression socks help with recovery IF you wear them AFTER running (not during). I wear compression socks 2-4 hours after long runs and hard workouts. Helps reduce leg heaviness. Research shows modest benefits for recovery, mainly improved blood flow.',
                    'I love compression socks for flights and long car rides after races. Prevents leg swelling and feels amazing. But for daily training recovery, not necessary. Focus on sleep and nutrition first - those have way bigger impact than compression gear.',
                    'Tried compression tights - couldn\'t tell any difference in recovery. Waste of $80 for me. But friend swears by compression socks after runs. Very individual. If you believe they help and they feel good, placebo effect is still real benefit. Try before investing heavily.',
                    'Compression during running = questionable benefits. Compression AFTER running = proven to reduce soreness. I wear compression calf sleeves for 3-4 hours post-long run. Legs feel less beat up next day. Not magic but noticeable improvement.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)
    
    def generate_running_apps_threads(self):
        """Generate running apps and technology threads"""
        
        threads = [
            {
                'subreddit': 'running',
                'title': 'Strava vs Garmin Connect - which is better?',
                'post': 'Have Garmin watch. Should I also use Strava or is Garmin Connect enough? What are advantages of each?',
                'responses': [
                    'Garmin Connect for detailed data/analysis. Strava for social/community features. I use both: Garmin Connect to review splits and metrics, Strava to see what friends are doing and join challenges. They sync automatically so no extra work. Best of both worlds.',
                    'Strava has better social features: segments (compete on specific routes), clubs, activity feed. Garmin Connect has better training analysis: deeper metrics, training load, recovery advisor. If you care about community, add Strava. If you just track runs, Garmin Connect is sufficient.',
                    'Strava free version is limited now (no route planning, no segments leaderboard). Strava Premium ($60/year) unlocks features. I tried Premium for year, didn\'t use most features, went back to free. Garmin Connect is free and has everything I need. Depends on priorities.',
                    'I switched from Strava to Garmin Connect only - simplified my life. One less app to check, one less social feed to scroll. Garmin Connect tracks everything I need. Unless you really value Strava\'s community features, Garmin Connect alone is plenty.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Best free running apps for beginners?',
                'post': 'Don\'t have running watch yet. What\'s best free app for tracking runs on phone?',
                'responses': [
                    'Strava (free version) is excellent. Tracks pace/distance/route, social features, works with phone GPS. I used it for 2 years before buying watch. Alternative: Nike Run Club (good free training plans), MapMyRun (route planning). All three are solid free options.',
                    'Nike Run Club is best free app in my opinion. Has guided runs (audio coaching), training plans, clean interface. I used NRC exclusively for 18 months, ran first marathon with it. Eventually upgraded to Garmin watch but NRC served me perfectly as beginner.',
                    'Strava free does everything most runners need: GPS tracking, pace stats, route saving, social features. The Premium features ($60/year) aren\'t necessary for casual runners. I\'ve used free Strava for 3 years, never felt limited. Save money for good shoes.',
                    'RunKeeper is underrated free option. Simple interface, reliable GPS, audio cues every mile. I prefer it over Strava (less social pressure/comparing). Just tracks my runs without the social media aspects. Perfect for runners who want simple tracking.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Training plan apps - worth paying for?',
                'post': 'Lots of apps offer training plans: Nike Run Club (free), Runkeeper (paid), Strava (paid), others. Worth paying or are free plans good enough?',
                'responses': [
                    'Nike Run Club has excellent FREE training plans for 5K through marathon. I used their half marathon plan - well-structured, audio-guided runs, completely free. No need to pay for training plan apps unless you want very specialized coaching.',
                    'I paid for personalized plan through TrainingPeaks ($100-200). Worth it because it adapted based on my progress and HR data. Generic free plans work fine but personalized coaching accounts for YOUR fitness level and recovery. Depends on goals and budget.',
                    'Free plans are good enough for most runners. I used Hal Higdon free plans (website) for first 3 marathons. Simple PDF you follow. No app needed. Saved hundreds on coaching apps. Unless you\'re pursuing competitive times, free plans work great.',
                    'RunKeeper Go ($40/year) was worth it for me - training plans adjust based on missed workouts, weather-triggered rest days. The adaptive nature helped me stay on track. But hardcore runners might need more sophisticated plans. Middle-ground option.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'GPS accuracy issues - why does my watch think I ran extra?',
                'post': 'Ran measured 5K course. Watch said 5.2K. GPS always shows 3-5% longer than actual. Is my watch broken?',
                'responses': [
                    'GPS accuracy issues are normal. Tall buildings, tree cover, tunnels cause signal bounce. 3-5% error is typical. GPS tracks your wrist movement too - if you swing arms wide, adds extra distance. Run measured track mile - if watch shows 1.05 miles, that\'s normal accuracy.',
                    'All GPS watches have some error. My Garmin is usually 1-2% long. For racing, trust the course mile markers not your watch. For training, the slight error doesn\'t matter - consistency is what counts. As long as error is consistent, you can still track improvement.',
                    'Some watches have better GPS than others. Garmin Forerunner series is pretty accurate (1-2% error). Apple Watch can be 5-10% off especially in cities. If accuracy matters, consider dedicated running watch. But for training purposes, even 5% error is fine.',
                    'Calibrate your watch on known distance. Run measured track 4 laps (1 mile), manually correct the distance in watch settings. This improves accuracy for future runs. I calibrated mine and error dropped from 5% to 2%. Small effort, noticeable improvement.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)
    
    def generate_music_podcasts_threads(self):
        """Generate music and podcasts while running threads"""
        
        threads = [
            {
                'subreddit': 'running',
                'title': 'Running with music vs no music - which do you prefer?',
                'post': 'Always run with music. Friend says I should try running without music to "be present". Does running without music actually improve the experience?',
                'responses': [
                    'I do both: music for hard workouts (motivating), no music for easy runs (meditative). Music helps me push through tough intervals. Silence helps me tune into body and enjoy surroundings on easy days. Variety keeps running interesting.',
                    'Ran with music for years, tried no music for a month. Revelation! I actually enjoyed the sounds of nature, my breathing rhythm, being present. Now I rarely use music except for races. That said, everyone\'s different - use what works for you.',
                    'Music is essential for me. Running is boring without it. The right playlist makes difference between good run and great run. My friend runs music-free and loves it. This is personal preference thing - experiment and do what makes YOU enjoy running more.',
                    'Compromise: music for first half of run, no music for second half. Gets you into rhythm with music, then challenges you to maintain without external motivation. This trained me to run strong without relying on music. Useful skill for races where headphones not allowed.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Best running playlists - what music gets you through tough miles?',
                'post': 'Need new running music. Current playlist is stale. What songs/genres work best for running?',
                'responses': [
                    'High BPM (160-180) electronic/dance music for tempo runs and intervals. Rock for long runs. I have different playlists for different workouts: "Speed" playlist all 170+ BPM electronic, "Long Run" playlist rock/indie. Match music energy to workout intensity.',
                    'I love 80s rock for running - consistent beat, energizing without being frantic. Journey, Bon Jovi, Queen. Also: movie soundtracks (Hans Zimmer, Two Steps from Hell) for epic long run motivation. Avoid music with tempo changes - consistent BPM matters.',
                    'Spotify has running playlists curated by pace (150 BPM, 160 BPM, etc). I use "Beast Mode" playlist for workouts - all high energy rap/electronic. For easy runs I prefer podcasts over music (keeps mind engaged without driving pace up).',
                    'Don\'t sleep on audiobooks for long runs. I listen to music for first 30min to get into rhythm, then switch to audiobook. Makes 2+ hour runs fly by. Mystery/thriller books work great - engaging enough to distract from fatigue.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Best running podcasts - recommendations?',
                'post': 'Want to listen to podcasts during easy runs. What running podcasts do you recommend?',
                'responses': [
                    'Running-specific podcasts: Ali on the Run Show (interviews with runners), Ten Junk Miles (funny running podcast), The Running Public (training/racing content). Non-running: any podcast you enjoy works for easy runs. I listen to true crime podcasts - engaging but doesn\'t distract from running.',
                    'I prefer non-running podcasts for runs. Running podcasts make me think too much about running. On easy runs I want mental break. My favorites: comedy podcasts (makes miles fly by laughing), history podcasts (educational), storytelling podcasts. Save run-talk for running groups.',
                    'Audiobooks > podcasts for long runs. Podcasts are 30-60min episodes - awkward stopping mid-episode. Books continue seamlessly across multiple runs. I burned through 15 books last marathon training cycle. Made long runs something to look forward to.',
                    'Test different formats: some people hate podcasts while running (can\'t focus), others love them (time flies). I can\'t do podcasts during workouts (need to focus on pace) but love them on easy runs (distraction from boredom). Try it on easy run and see.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Bone conduction headphones - worth it for running?',
                'post': 'Seeing lots about bone conduction headphones (Shokz, etc) for safe running. Are they better than regular earbuds?',
                'responses': [
                    'Bone conduction = safer because ears stay open (hear traffic/bikes). Sound quality is worse than earbuds but safety tradeoff is worth it. I use Shokz for all outdoor runs. Can hear approaching cars while still enjoying music. Peace of mind is huge.',
                    'Love bone conduction for outdoor runs, hate them for treadmill (sound quality too poor in noisy gym). I use bone conduction outside, regular earbuds on treadmill. The safety aspect of hearing surroundings is real benefit. Have avoided several bike/car close calls because I heard them.',
                    'Tried bone conduction, returned them. Sound quality was too poor for me (lots of bass music, didn\'t translate well). Stuck with regular earbuds but keep volume low enough to hear traffic. Bone conduction works great for some people though - worth trying if safety is priority.',
                    'Shokz are game-changer for group runs. Can listen to music AND hear conversation with running partners. Also great for trails (hear wildlife/other runners approaching). Paid $130, use them for every run. Best running investment I\'ve made.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)
    
    def generate_health_conditions_threads(self):
        """Generate running with health conditions threads"""
        
        threads = [
            {
                'subreddit': 'running',
                'title': 'Running with asthma - tips for managing it?',
                'post': 'Diagnosed with exercise-induced asthma. Want to keep running. How do I manage symptoms and stay safe?',
                'responses': [
                    'Use rescue inhaler 15min before runs. I do 2 puffs pre-run, carry inhaler in running belt just in case. Cold air triggers mine so I wear buff over mouth in winter. Also: longer warmup (15min easy) helps open airways before harder efforts. Talk to doctor about control inhaler.',
                    'My asthma management: daily control inhaler (Advair), rescue inhaler pre-run, avoid running in extreme cold or high pollen days. With medication and precautions I run 40 mpw no issues. Don\'t let asthma stop you - just need proper management. Work with pulmonologist.',
                    'Pay attention to air quality index. I don\'t run outside when AQI is over 100 (use treadmill instead). Cold dry air and high pollution both trigger my asthma. Also: nasal breathing in winter reduces airway irritation. Mouth breathing brings cold air directly to lungs.',
                    'Build up slowly. My asthma was bad when starting running - could barely run 2min. Stayed at easy pace, used C25K program over 12 weeks. Lungs adapted, asthma symptoms decreased significantly with training. Now I run half marathons. Consistent easy running actually improved my asthma control.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Running and high blood pressure - is it safe?',
                'post': 'Recently diagnosed with high blood pressure. Doctor cleared me to run but I\'m nervous. Any runners manage HBP successfully?',
                'responses': [
                    'Running actually HELPS lower blood pressure long-term. I was diagnosed with HBP at 180/110. Started running (with doctor clearance and medication), lost 30 lbs, BP now 125/80. Running is one of best interventions for HBP. Just follow doctor\'s guidance and monitor.',
                    'Take medication consistently, monitor BP regularly, avoid overtraining. I run 45 mpw with controlled HBP (on medication). Key is: easy days truly easy (HR under 140), adequate recovery, don\'t push through excessive fatigue. Running is safe and beneficial with proper management.',
                    'Start conservatively even if doctor cleared you. I began with walk/jog intervals, built slowly to continuous running. Took 4 months to reach 20 mpw. BP improved throughout. Now running 35 mpw, BP is normal range. Patience and consistency beat aggressive training.',
                    'Get heart rate monitor. Stay in lower HR zones until fitness improves. I keep easy runs under 65% max HR for first 3 months. As cardiovascular fitness improved, BP dropped. After 6 months running, doctor reduced my BP medication. Running is excellent BP management tool.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Running over 40 - different approach needed?',
                'post': 'Just turned 40, been running 5 years. Noticed recovery takes longer, more prone to injury. Do I need to adjust training for age?',
                'responses': [
                    'Recovery matters MORE as we age. I\'m 43, run 50 mpw but need 2 complete rest days (used to need 1). Also: more mobility work, longer warmups, ice bath after hard efforts. You can maintain volume but need better recovery practices. Listen to body more carefully.',
                    'Strength training becomes essential over 40. I added 2x weekly strength sessions (focusing on single-leg work, core) and injury rate dropped dramatically. Age-related muscle loss is real - counteract it with resistance training. This kept me running strong through 40s.',
                    'I\'m 45, running better than in 30s because I\'m SMARTER now. I do: strict easy days, longer warmups, more strength work, better sleep, less junk mileage. Quality over quantity. Can\'t get away with bad habits like in 20s but with smart training, age is advantage (patience, discipline).',
                    'Consider masters-focused training plans. They typically have: lower weekly mileage, more recovery time between hard efforts, emphasis on strength/mobility. I switched to masters plan at 42 - less volume but better quality. PRs came despite being "over the hill". Age just requires adaptation.',
                ]
            },
            {
                'subreddit': 'running',
                'title': 'Running over 50 - realistic expectations?',
                'post': 'Starting running at age 52. Too late to run half marathon? What should I realistically expect starting this age?',
                'responses': [
                    'Definitely not too late! I started running at 54, completed half marathon at 56. Key is patience - took me 18 months to build to half marathon from zero. Longer adaptation period than younger runners but absolutely possible. Focus on consistency and injury prevention.',
                    'I\'m 58, run 35 mpw, regular half marathon racer. Started at 50. Age means: slower improvement rate, longer recovery needed, more attention to form/injury prevention. But cardiovascular system still adapts. Won\'t break records but can absolutely achieve running goals with smart training.',
                    'Medical clearance is important. Get stress test before starting running program over 50. I did this at 53 before marathon training - discovered minor heart issue, got treatment, now running safely. Better to know any issues upfront than discover during hard workout.',
                    'Strength training and mobility work are CRITICAL starting running after 50. I do: resistance training 2x week (prevents age-related muscle loss), yoga 1x week (maintains flexibility). This keeps me injury-free. Many over-50 runners skip strength - then wonder why they get hurt.',
                ]
            },
        ]
        
        for thread in threads:
            self._add_thread_from_dict(thread)

    def generate_complete_dataset(self):
        """Generate all thread categories - FULLY EXPANDED VERSION"""
        print("Generating comprehensive PaceWise dataset with Lydiard method content...")
        print("This will generate 150+ threads with 600+ responses...")
        print()
        
        # Generate Lydiard-specific content (~25 threads)
        print("Generating Lydiard base building threads...")
        self.generate_lydiard_base_building_threads()
        
        print("Generating Lydiard hill training threads...")
        self.generate_lydiard_hill_training_threads()
        
        print("Generating Lydiard anaerobic phase threads...")
        self.generate_lydiard_anaerobic_threads()
        
        print("Generating Lydiard coordination phase threads...")
        self.generate_lydiard_coordination_threads()
        
        print("Generating Lydiard taper threads...")
        self.generate_lydiard_taper_threads()
        
        # Generate comprehensive general content (~125 threads)
        print("Generating 5K training threads...")
        self.generate_5k_training_threads()
        
        print("Generating 10K training threads...")
        self.generate_10k_training_threads()
        
        print("Generating half marathon training threads...")
        self.generate_half_marathon_threads()
        
        print("Generating marathon training threads...")
        self.generate_marathon_training_threads()
        
        print("Generating ultra marathon threads...")
        self.generate_ultra_marathon_threads()
        
        print("Generating injury prevention threads...")
        self.generate_injury_prevention_threads()
        
        print("Generating nutrition/hydration threads...")
        self.generate_nutrition_hydration_threads()
        
        print("Generating mental strategies threads...")
        self.generate_mental_strategies_threads()
        
        print("Generating gear/shoes threads...")
        self.generate_gear_shoes_threads()
        
        print("Generating cross-training threads...")
        self.generate_cross_training_threads()
        
        print("Generating weather running threads...")
        self.generate_weather_running_threads()
        
        print("Generating beginner/first mile threads...")
        self.generate_beginner_first_mile_threads()
        
        print("Generating race day experience threads...")
        self.generate_race_day_experience_threads()
        
        print("Generating race day experience threads...")
        self.generate_race_day_experience_threads()
        
        print("Generating recovery/rest day threads...")
        self.generate_recovery_rest_threads()
        
        print("Generating running form/cadence threads...")
        self.generate_running_form_threads()
        
        print("Generating track workout threads...")
        self.generate_track_workout_threads()
        
        print("Generating running & weight loss threads...")
        self.generate_weight_loss_threads()
        
        print("Generating treadmill vs outdoor threads...")
        self.generate_treadmill_threads()
        
        print("Generating trail running threads...")
        self.generate_trail_running_threads()
        
        print("Generating running streaks/consistency threads...")
        self.generate_running_streaks_threads()
        
        print("Generating hydration gear threads...")
        self.generate_hydration_gear_threads()
        
        print("Generating shoe rotation threads...")
        self.generate_shoe_rotation_threads()
        
        print("Generating running groups/partners threads...")
        self.generate_running_groups_threads()
        
        print("Generating pre-run routine threads...")
        self.generate_pre_run_routine_threads()
        
        print("Generating post-run recovery threads...")
        self.generate_post_run_recovery_threads()
        
        print("Generating running apps/tech threads...")
        self.generate_running_apps_threads()
        
        print("Generating music/podcasts threads...")
        self.generate_music_podcasts_threads()
        
        print("Generating health conditions threads...")
        self.generate_health_conditions_threads()
        
        return self.threads

    def save_to_json(self, filename='running_data.json'):  
        """Save generated dataset to JSON file"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.threads, f, indent=2, ensure_ascii=False)
        
        # Calculate statistics
        total_responses = sum(len(thread['comments']) for thread in self.threads)
        
        # Count topics covered
        topics = set()
        for thread in self.threads:
            subreddit = thread['subreddit']
            topics.add(subreddit)
        
        print(f"\n{'='*60}")
        print("Dataset Generation Complete!")
        print(f"{'='*60}")
        print(f"Total threads: {len(self.threads)}")
        print(f"Total responses: {total_responses}")
        print(f"Average responses per thread: {total_responses/len(self.threads):.1f}")
        print(f"Topics/subreddits covered: {len(topics)}")
        print(f"Output file: {filename}")
        print(f"File size: {len(json.dumps(self.threads))/1024:.1f} KB")
        print(f"{'='*60}")


if __name__ == "__main__":  # <-- This should have NO indentation
    generator = PaceWiseDatasetGenerator()
    threads = generator.generate_complete_dataset()
    generator.save_to_json('running_data.json')