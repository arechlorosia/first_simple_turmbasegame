import os, time, json, sys, random

def sleep():
	time.sleep(0.036)
def slep():
	time.sleep(0.011)

def clear():
	match os.name:
		case "posix": os.system("clear")
		case "nt": os.system("cls")
		
def hall(destination):
	destination()
nt = "\n"
z = 25*"="
file = "data.json"

class data:
	#win value is in getDATA function on stats class
	def create(name):
		global win
		#ONLY FOR FIRST EXC WHEN THERES NO FILE
		modif = open(file,"w")
		win = 0
		template = '{\n"win" : {{count}},\n"acc1":[{\n\t"name": "{{nick}}"\n}]\n}'
		template = template.replace('{{nick}}',name)
		template = template.replace("{{count}}",str(win))
		modif.write(template)
		modif.close()
	def recreate(name, win):
		modif = open(file,"w")
		template = '{\n"win" : {{count}},\n"acc1":[{\n\t"name": "{{nick}}"\n}]\n}'
		template = template.replace('{{nick}}',name)
		template = template.replace("{{count}}",str(win))
		modif.write(template)
		modif.close()
		
class lobby:
	def layout():
		global lobbytitle,optA,optB,optC
		lobbytitle = " [#] Simple Turnbase Game"
		optA = " [01] Start"
		optB = " [02] See statistics"
		optC = " [00] Close program"
	def main():
		lobby.layout()
		global lobbytitle,optA,optB,optC
		for text in z,lobbytitle,z,optA, optB, optC, z:
			print(text);sleep()
		activate = True
		while activate:
			try:
				userinput = int(input("\t > "))
				if userinput == 1:
					activate = False
					clear();lobby.choosePL()
				elif userinput == 2:
					activate = False
					clear();stats.main()
				elif userinput == 0:
					activate = False
					clear();break
				else:
					error.warning(number);lobby.main()
				break
			except ValueError:
				error.warning(number);lobby.main()
				break
	def noactmessage():
		global name
		message = "  [?] You dont have an account,\n  [=] Let's create one."
		for a in z,message,z:
			print(a);sleep()
		name = input("  [#] Name: ");sleep();print(z)
		sleep()
		print(" [#] Save {}?\n Enter to confirm or type \"no\" to cancel.".format(name));sleep()
		print(z);sleep()
		confirm = input("\t > ")
		if confirm in ["no","No","NO","nah","g","gak","ga"]:
			clear(); hall(lobby.noactmessage)
		sleep();clear();sleep();print(z);sleep()
		print(" [✓] Saved. Enter to continue.")
		sleep();print(z);sleep()
		input();data.create(name)
	def choosePL():
		title = " [#] Choose Your Character"
		for header in z, title, z:
			print(header); sleep()
		print(" [01] {}\n [02] {}\n [03] {}\n [04] {}\n [05] {}\n {}\n [00] Back".format(odot.name, ogip.name, neutron.name, jaki.name, xi.name, z))
		sleep();print(z);sleep()
		try:
			userinput = int(input("\t > "))
			match userinput:
				case 1: clear();lobby.chooseEN(odot, pisangsambal, pusarmanado)
				case 2: clear();lobby.chooseEN(ogip, kicaumania, amukpadang)
				case 3: clear();lobby.chooseEN(neutron, kutukjambi, astrosad)
				case 4: clear();lobby.chooseEN(jaki, nerdtrad, sbact)
				case 5: clear();lobby.chooseEN(xi, commsp, tian)
				case 0: clear();lobby.main()
				case _: clear(); error.warning(number);clear();lobby.choosePL()
		except ValueError:
			error.warning(number)
			lobby.choosePL()
	def chooseEN(player, skillA, skillB):
		title = " [#] Choose Your Enemy"
		for header in z, title, z:
			print(header); sleep()
		print(" [01] {}\n [02] {}\n [03] {}\n [04] {}\n [05] {}\n{}\n [00] Back".format(odot.name, ogip.name, neutron.name, jaki.name, xi.name, z))
		sleep();print(z);sleep()
		try:
			userinput = int(input("\t > "))
			match userinput:
				case 1: clear();game.opening(player, skillA, skillB, odot, pisangsambal, pusarmanado)
				case 2: clear();game.opening(player, skillA, skillB, ogip, kicaumania, amukpadang)
				case 3: clear();game.opening(player, skillA, skillB, neutron, kutukjambi, astrosad)
				case 4: clear();game.opening(player, skillA, skillB, jaki, nerdtrad, sbact)
				case 5: clear();game.opening(player, skillA, skillB, xi, commsp, tian)
				case 0: clear();lobby.choosePL()
				case _: clear();error.warning(number);clear();lobby.chooseEN(player, skillA, skillB)
		except ValueError:
			clear()
			error.warning(number)
			lobby.chooseEN(player, skillA, skillB)

class stats:
	def gotDATA():
		global username, win
		transfer = open(file)
		data = json.loads(transfer.read())
		for value in data['acc1']:
			username = value["name"]
			if username == "":
				username = "Untitled account"
		win = data["win"]
	def cn():
		title = " [%] Enter your new name"
		for header in z, title:
			print(header); sleep()
		userinput = input(" [>] ");sleep();print(z)
		title = " [+] Saving data......" 
		data.recreate(userinput, win)
		for run in title + '\n':
			sys.stdout.write(run)
			sys.stdout.flush()
			time.sleep(0.042)
		time.sleep(0.9); print(z);sleep()
		print(" [✓] Saved.\n"+"="*25);time.sleep(0.3)
		stats.main()
	def layout():
		global title, optEdit, playerwins, message, cOne, cTwo, cThree, cFour, cFive, back
		title = " [✓] {} ".format(username)
		optEdit = " [09] Edit Name"
		playerwins = " [=>] Win: {}".format(win)
		message = " [+] See Character Stats"
		cOne = " [01] {}".format(odot.name)
		cTwo = " [02] {}".format(ogip.name)
		cThree = " [03] {}".format(neutron.name)
		cFour = " [04] {}".format(jaki.name)
		cFive = " [05] {}".format(xi.name)
		back = " [00] Back to lobby"
	def main():
		clear(); stats.gotDATA(); stats.layout()
		for show in z, title, playerwins, z, message, z, cOne, cTwo, cThree, cFour, cFive, z, back, optEdit, z:
			print(show);sleep()
		while True:
			try:
				userinput = int(input("\t > "))
				match userinput:
					case 1: clear();stats.showstats(odot);break
					case 2: clear();stats.showstats(ogip);break
					case 3: clear();stats.showstats(neutron);break
					case 4: clear();stats.showstats(jaki);break
					case 5: clear();stats.showstats(xi);break
					case 9: clear();stats.cn();break
					case 0: clear();lobby.main();break
					case _: clear();error.warning(number);clear();stats.main();break
			except ValueError:
				clear();error.warning(number)
				stats.main()
	def showstats(opt):
		clear()
		header = " [∆] {}'s stats".format(opt.name)
		point = " [+] Max HP: {}\n [+] Max MP: {}".format(opt.health, opt.mana)
		atkheal = " [#] ATK: {}\n [#] Heal: {}".format(opt.attack, opt.heal)
		regen = " [%] MP Regeneration: {}".format(opt.regen)
		atkcost = " [=] Attack Cost: {}".format(opt.atkcst)
		back = " [00] Back to last page"
		for show in z, header, z, point, atkheal, regen, atkcost, z, back, z:
			print(show); sleep()
		while True:
			try:
				userinput = int(input("\t > "))
				if userinput == 0:
					clear(); stats.main()
					break
			except ValueError:
				error.warning(number)
				stats.showstats(opt)
				
def endgame(player, enemy, turn):
	global win
	stats.gotDATA()
	win = win + 1
	data.recreate(username, win)
	game.win(player, enemy, turn)
	
def losegame(player, enemy, turn):
	game.lose(player, enemy, turn)

class game:
	def layout(player, skillA, skillB, enemy, dmg):
		global pl_name, pl_stLabel, pl_ndLabel, en_name, en_stLabel, optionsatk, optionskillA, optionskillB, skipturn, escapeopt, effectingame, statlog
		pl_name = " [∆] {} (you)".format(player.name)
		pl_stLabel = " [#] HP: {}/{}      [#] ATK: {}".format(player.currenthp, player.health, player.attack)
		pl_ndLabel = " [&] MP: {}/{}      [=] Heal: {}".format(player.currentmp, player.mana, player.heal)
		en_name = " [∆] {} (enemy)".format(enemy.name)
		en_stLabel = " [#] HP: {}/{}      [#] ATK: {}".format(enemy.currenthp, enemy.health, enemy.attack)
		optionsatk = " [01]=> Attack"
		if player.currentmp >= skillA.cost:
			optionskillA = " [02]=> {} [{}]".format(skillA.name, skillA.cost)
		else:
			optionskillA = "\x1b[1;90m [02]=> {} [{}]\x1b[1;00m".format(skillA.name, skillA.cost)
		if player.currentmp >= skillB.cost:
			optionskillB = " [03]=> {} [{}]".format(skillB.name, skillB.cost)
		else:
			optionskillB = "\x1b[1;90m [03]=> {} [{}]\x1b[1;00m".format(skillB.name, skillB.cost)
		skipturn = " [09]=> Skip turn"
		escapeopt = " [00] Escape from battle"
		effectingame = " [O] Effect: {}".format(enemy.currentstatus)
		statlog = " [=] DMG Deal: {}".format(dmg)
	def opening(player, skillA, skillB, enemy, enskillA, enskillB):
		global lasting,dura,lastDMG; print(z);sleep()
		print(" [÷] Every turn will give you {} MP.".format(player.regen))
		print(z);sleep()
		input(" [ENTER] to continue.");clear()
		lasting = True; dura = 0; turn = 1; lastDMG = 0
		game.battle(player, skillA, skillB, enemy, enskillA, enskillB, dura, turn, lastDMG)
	def battle(player, skillA, skillB, enemy, enskillA, enskillB, dura, turn, dmg):
		if dura == 0:
			enemy.currentstatus = "Neutral"
		game.layout(player, skillA, skillB, enemy, dmg)
		for show in z, pl_name, z, pl_stLabel, pl_ndLabel, z, en_name, en_stLabel, z, optionsatk, optionskillA, optionskillB, skipturn, z, effectingame, statlog, z, escapeopt, z:
			print(show);slep()
		#game.a(player, skillA, skillB, enemy, dura)
		if player.currentmp >= player.atkcst:
			try:
				ingame = int(input("\t > "))
				game.mechanic(player, skillA, skillB, enemy, enskillA, enskillB, ingame, dura, turn, dmg)
			except ValueError:
				clear();error.warning(number)
				game.battle(player, skillA, skillB, enemy, enskillA, enskillB, dura, turn, dmg)
		elif player.currentmp < player.atkcst:
			print(" [#] Skipping turn to refill MP.")
			time.sleep(1.4)
			clear(); turn = turn +1;dmg = 0
			game.sideeff(player, enemy, skillA, skillB, enskillA, enskillB, dura, turn, dmg)
			if dura >= 0:
				dura = dura -1
				game.battle(player,skillA,skillB,enemy,enskillA,enskillB,dura,turn,dmg)
			else:
				game.battle(player,skillA,skillB,enemy,enskillA,enskillB,dura,turn,dmg)
	def mechanic(pl, skA, skB, en, enskA, enskB, inp, dura, turn, dmg):
		if inp == 1:
			pl.currentmp = pl.currentmp-pl.atkcst
			en.currenthp = en.currenthp-pl.attack
			if pl.currentmp < 1:
				pl.currentmp = 0
			if en.currentmp < 1:
				en.currentmp = 0
			if en.status == skA.effname:
				dmg = pl.attack + skA.eff
				turn = turn + 1
				game.sideeff(pl, en, skA, skB, enskA, enskB, dura, turn, dmg)
			elif en.status == skB.effname:
				dmg = pl.attack + skB.eff
				turn = turn + 1
				game.sideeff(pl, en, skB, skA, enskA, enskB, dura, turn, dmg)
			else:
				dmg = pl.attack; turn = turn + 1
				game.sideeff(pl,en,skA,skB,enskA,enskB, dura, turn, dmg)
		elif inp == 2:
			if pl.currentmp >= skA.cost:
				pl.currentmp = pl.currentmp-skA.cost
				en.currenthp = en.currenthp-skA.dmg
				en.currentstatus = skA.effname
				if pl.currentmp < 1:
					pl.currentmp = 0
				if en.currentmp < 1:
					en.currentmp = 0
				dura = skA.dura; dmg = skA.dmg
				turn = turn + 1
				game.sideeff(pl, en, skA, skB, enskA, enskB, dura, turn, dmg)
			else:
				clear()
				error.warning(game.battle(pl, skA, skB, en, enskA, enskB, dura, turn, dmg), isntEnough)
		elif inp == 3:
			if pl.currentmp >= skB.cost:
				pl.currentmp = pl.currentmp-skB.cost
				en.currenthp = en.currenthp-skB.dmg
				if pl.currentmp < 1:
					pl.currentmp = 0
				if en.currentmp < 1:
					en.currentmp = 0
				en.currentstatus = skB.effname
				dura = skB.dura; dmg = skB.dmg
				turn = turn + 1
				game.sideeff(pl,en, skB, skA, enskB, enskA, dura, turn, dmg)
			else:
				clear()
				error.warning(isntEnough)
				game.battle(pl, skA, skB, en, enskA, enskB, dura, turn, dmg)
		elif inp == 9:
			dmg = 0; turn = turn + 1
			game.sideeff(pl, en, skA, skB, enskA, enskB, dura, turn, dmg)
		elif inp == 0:
			clear();game.restart(pl,en, lobby.main)
		else:
			clear();error.warning(number)
			game.battle(pl, skA, skB, en, enskA, enskB, dura, turn, dmg)
	def regeneration(player, skB, skill, enemy, enskB, enskill, duration, turn, dmg, idused):
		if player.currentmp <= player.mana:
			player.currentmp = player.currentmp + player.regen
			if player.currentmp >= player.mana:
				player.currentmp = player.mana
		if enemy.currentmp <= enemy.mana:
			enemy.currentmp = enemy.currentmp + enemy.regen
			if enemy.currentmp >= enemy.mana:
				enemy.currentmp = enemy.mana
		if turn % 3 == 0:
			if player.currenthp < player.health:
				player.currenthp = player.currenthp + player.heal
				if player.currenthp > player.health:
					playercurrenthp = player.health
		elif turn > 3:
			if turn % 3 in [1]:
				if enemy.currenthp < enemy.health:
					enemy.currenthp = enemy.currenthp + enemy.heal
					if enemy.currenthp > enemy.health:
						enemy.currenthp = enemy.health
		if turn % 2 == 1:
			if idused == 1:
				game.battle(player, skill, skB, enemy, enskill, enskB, duration, turn, dmg)
			elif idused == 2:
				game.battle(player, skill, skB, enemy, enskB, enskill, duration, turn, dmg)
		elif turn % 2 == 0:
			if idused == 1:
				opponent.turning(player, skill, skB, enemy, enskill, enskB, duration, turn, dmg)
			elif idused == 2:
				opponent.turning(player, skB, skill, enemy, enskill, enskB, duration, turn, dmg)
	def sideeff(player, enemy, skill, skB, enskill, enskB, duration, turn, dmg):
		global idused
		if enemy.currentstatus != "Neutral":
			if duration != skill.dura:
				enemy.currenthp = enemy.currenthp-skill.eff
			duration = duration -1
		if enemy.currenthp < 1:
			enemy.currenthp = 0
			endgame(player, enemy, turn)
		elif player.currenthp < 1:
			player.currenthp = 0
			losegame(player, enemy, turn)
		elif skill.id == 1 or enskill.id == 1:
			clear(); idused = 1
			game.regeneration(player, skB, skill, enemy, enskB, enskill, duration, turn, dmg, idused)
		elif skill.id == 2 or enskill.id == 2:
			clear(); idused = 2###
			game.regeneration(player, skill, skB, enemy, enskB, enskill, duration, turn, dmg, idused)
	def win(player, enemy, turn):
		global win
		clear()
		for header in z, pl_name, z, pl_stLabel, pl_ndLabel, z:
			print(header);sleep()
		message = " [#] You win."
		messageB = " [#] {} defeated.".format(enemy.name)
		messageC =" [#] Turn: {}".format(turn)
		option = " [00] Return to lobby"
		for header in messageC, message, messageB, z, option, z:
			print(header);sleep()
		try:
			userinput = int(input("\t > "))
			if userinput == 0:
				clear(); game.restart(player, enemy, lobby.main)
			else:
				clear(); error.warning(number);clear()
				game.win(player, enemy, turn)
				game.restart(player, enemy, lobby.main)
		except:
			clear()
			error.warning(number);clear()
			game.win(player, enemy, turn)
	def lose(player, enemy, turn):
		global win
		clear()
		for header in z, pl_name, z, pl_stLabel, pl_ndLabel, z:
			print(header);sleep()
		message = " [#] You lose..."
		messageB = " [#] {} has win the battle.".format(enemy.name)
		messageC =" [#] Turn: {}".format(turn)
		option = " [00] Return to lobby"
		for header in messageC, message, messageB, z, option, z:
			print(header);sleep()
		try:
			userinput = int(input("\t > "))
			if userinput == 0:
				clear(); game.restart(player, enemy, lobby.main)
			else:
				clear(); error.warning(number);clear()
				game.lose(player, enemy, turn)
				game.restart(player, enemy, lobby.main)
		except:
			clear()
			error.warning(number)
			game.lose(player, enemy, turn)
	def restart(player, enemy, back):
		player.currenthp = player.health
		player.currentmp = player.mana
		enemy.currenthp = enemy.health
		enemy.currentmp = enemy.mana
		back()

class character:
	def __init__(self, name, hp, mp, atk, skillA, skillB, heal, regen, attack_cost):
		self.name = name; self.health = hp
		self.mana = mp; self.attack = atk
		self.skillA = skillA; self.skillB = skillB
		self.heal = heal; self.regen = regen
		self.atkcst = attack_cost
		self.currenthp = hp; self.currentmp = mp
		self.fullhp = hp; self.fullmp = mp
		self.status = "Neutral"; self.currentstatus = "Neutral"
		self.route = 0; self.ultiA = 0; self.ultiB = 0
	def refreshchar():
		global odot, ogip, neutron, jaki, xi
		odot = character("Odot 24", 180, 32, 11, "Pisang Sambal", "Pusaran Manado", 4, 4, 5)
		ogip = character("Ogip si Anjing", 165, 28, 9, "Kicau Mania", "Amukan Padang", 3, 4 ,5)
		neutron = character("Bintang Neutron", 170, 30, 10, "Kutukan Jambi", "Astronomy Sadness", 3, 4, 5)
		jaki = character("Jaki D. Cantika", 175, 32, 10, "Nerd Trader", "Sesboy Act", 4, 4, 5)
		xi = character("Xi Jinping", 250, 50, 15, "Communist Speech", "Tiananmen Scale", 3, 4, 7)

class skill:
	def __init__(self, name, damage, cost, effect, duration, effect_name, id):
		self.name = name; self.dmg = damage
		self.cost = cost; self.eff = effect
		self.dura = duration; self.id = id
		self.effname = effect_name
	def load():
		global pisangsambal, pusarmanado, kicaumania, amukpadang
		global kutukjambi, astrosad, nerdtrad, sbact, commsp, tian
		pisangsambal = skill("Pisang Sambal", 27, 12, 2, 2, "Nausea", 1)
		pusarmanado = skill("Pusaran Manado", 40, 20, 3, 2, "Strong Headache", 2)
		kicaumania = skill("Kicau Mania", 25, 12, 1, 2, "Anxiety", 1)
		amukpadang = skill("Amukan Padang", 42, 21, 2, 3, "Trauma", 2)
		kutukjambi = skill("Kutukan Jambi", 24, 11, 1, 4, "Delusion", 1)
		astrosad = skill("Astronomy Sadness", 43, 20, 2, 4, "Socialization", 2)
		nerdtrad = skill("Nerd Trader", 20, 12, 2, 4, "Lust", 1)
		sbact = skill("Sesboy Act", 48, 21, 3, 2, "Madness", 2)
		commsp = skill("Communist Speech", 30, 13, 1, 3, "Anxiety", 1)
		tian = skill("Tiananmen Scale", 50, 23, 4, 2, "Madness", 2)

class error:
	def layout():
		global number, isntEnough
		number = (" [@] Please input correctly.")
		isntEnough = (" [@] MP is insufficient.")
	def warning(type):
		error.layout();clear()
		global number, isntEnough
		num = 1
		while (num < 4):
			print(type)
			time.sleep(0.21); clear(); time.sleep(0.1)
			num = num + 1

#essential system
class opponent:
	def turning(player, skA, skB, enemy, enskA, enskB, dura, turn, dmg):
		global syst
		opponent.whichsys()
		if turn % 2 == 0:
			if syst == 1:
				opponent.enemyscreen(player, skA, skB, enemy, enskA, enskB, dura, turn, dmg)
				input()
				opponent.mechanicA(player, skA, skB, enemy, enskA, enskB, dura, turn, dmg)
			else:
				opponent.enemyscreen(player, skA, skB, enemy, enskA, enskB, dura, turn, dmg)
				input()
				opponent.mechanicA(player, skA, skB, enemy, enskA, enskB, dura, turn, dmg)
		elif turn % 2 == 1:
			game.mechanic(player, skA, skB, enemy, enskA, enskB, dura, turn, dmg)
	def enemyscreen(player, skA, skB, enemy, enskA, enskB, dura, turn, dmg):
		game.layout(player, skA, skB, enemy, dmg)
		enturn = " [%] Enemy turn >><<"
		for show in z, pl_name, z, pl_stLabel, pl_ndLabel, z, en_name, en_stLabel, z, effectingame, statlog, z, escapeopt, z, enturn:
			print(show);slep()
	def whichsys():
		global syst
		syst = random.randint(1,3)
	#system 1 route
	def mechanicA(pl, skA, skB, en, enskA, enskB, dura, turn, dmg):
		#skA
		if en.route == 1 and en.ultiA == 0:
			if en.currentmp >= enskA.cost:
				en.ultiA = en.ultiA + 1; en.route = 0
				pl.currenthp = pl.currenthp - enskA.dmg
				en.currentmp = en.currentmp - enskA.cost
				turn = turn + 1
				dmg = enskA.dmg
				game.sideeff(pl, en, skA, skB, enskA, enskB, dura, turn, dmg)
			else:
				pl.currenthp = pl.currenthp - en.attack
				en.currentmp = en.currentmp - en.atkcst
				turn = turn + 1
				dmg = en.attack
				game.sideeff(pl, en, skA, skB, enskA, enskB, dura, turn, dmg)
		#skB
		elif en.route == 2 and en.ultiA == 1:
			if en.currentmp >= enskB.cost:
				en.ultiA = 0; en.ultiB = en.ultiB + 1
				en.route = 0
				pl.currenthp = pl.currenthp - enskB.dmg
				en.currentmp = en.currentmp - enskB.cost
				turn = turn + 1
				dmg = enskB.dmg
				game.sideeff(pl, en, skA, skB, enskB, enskA, dura, turn, dmg)
			else:
				pl.currenthp = pl.currenthp - en.attack
				en.currentmp = en.currentmp - en.atckst
				turn = turn + 1
				dmg = en.attack
				game.sideeff(pl, en, skA, skB, enskB, enskA, dura, turn, dmg)
		#attack and effect
		else:
			pl.currenthp = pl.currenthp - en.attack
			en.currentmp = en.currentmp - en.atkcst
			en.route = en.route + 1
			if pl.status == enskA.effname:
				dmg = en.attack + enskA.eff
				turn = turn + 1
				game.sideeff(pl, en, skA, skB, enskA, enskB, dura, turn, dmg)
			elif pl.status == enskB.effname:
				dmg = en.attack + enskB.eff
				turn = turn + 1
				game.sideeff(pl, en, skA, skB, enskA, enskB, dura, turn, dmg)
			else:
				dmg = en.attack; turn = turn + 1
				game.sideeff(pl, en, skA, skB, enskA, enskB, dura, turn, dmg)

if __name__ == '__main__':
	character.refreshchar()
	skill.load(); stats.gotDATA()
	"""
	stats.gotDATA()
	win = win + 1;data.recreate(username, win)
	player = ogip; enemy = ogip; turn = 69
	game.layout(ogip, kicaumania, amukpadang, ogip, 100)
	game.win(player, enemy, turn)"""
	#stats.cn()
	#stats.main()
	error.layout()
	lobby.main()
	#game.sideeff(ogip, ogip, "Kicau Mania", 2)