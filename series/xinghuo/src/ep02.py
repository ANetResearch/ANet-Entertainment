"""Source of series/xinghuo/ep02.json (format 2). Run: python series/xinghuo/src/ep02.py"""
import json, os
def S(t, size, move, block, start, mid, end, mood, blur, say=()):
    return {"t": t, "size": size, "move": move, "block": block, "start": start, "mid": mid, "end": end, "mood": mood, "blur": blur, "say": [list(x) for x in say]}
ICE = "Blocking lock: the engine and its plasma column stay in the background; Amu and Luosi always on frame left facing right; the giant machine Zero stands behind Amu at frame left-centre; Cassius and his warriors always on frame right facing left; these sides never swap."
ICE2 = "Blocking lock: Amu and Luosi on frame left; Cassius at frame centre; Inquisitor Vela and her landed gunship (a dark angular gothic dropship with its ramp down and twin gun turrets on its roof) on frame right; the engine and plasma column in the background; these sides never swap."
BRIDGE = "Blocking lock: the viewport is in the depth of the frame; Vela on the pulpit at frame centre, Hex at the consoles on frame left; these sides never swap."
AMU = "State lock: frost on his shoulders and stubble, breath steams."
CA = "State lock: helmet off, bare head."
Z = "It stands at its full twelve metres; a human reaches only to its ankle."
C = []
C.append({"id": "s01", "dur": 12, "loc": "xh_surface", "lock": ICE + " The torpedo, a black iron cylinder as large as a railway locomotive with a burning engine, falls from the top of the frame.",
 "subj": [["xh_zero", Z + " It stands at frame centre and raises both arms to the sky."], ["amu", AMU + " At its foot on frame left."], ["xh_cassius", CA + " Locked in his armour at frame right, face lifted."]],
 "summary": "The extermination torpedo screams down; the Iron Man raises its hands, the torpedo's engine cuts out like a switch, and it settles into the giant's arms.",
 "beats": [
  S(0, "low-angle wide shot", "the camera tilts up fast from Amu to the falling torpedo, shaking with the roar", "Zero at frame centre with both arms raised, the torpedo falling from the top of the frame.", "the torpedo's fire lights the whole plain orange.", "it fills the sky, a locomotive of black iron on a pillar of flame.", "Zero's open hands reach up to meet it.", "the end arriving", "snow streaks blur across the lens.", []),
  S(3.5, "close-up", "slow push-in on the band of white light", "the faceless head at frame centre, orange fire reflected on its plating.", "the band of light is steady.", "it pulses once.", "above it the roaring fire cuts out as if a switch were thrown; the orange light on the plating dies to blue.", "a command given without a word", "falling embers are soft points.", []),
  S(6.5, "wide shot", "slow crane down from the torpedo to the giant's feet as the weight arrives", "Zero at frame centre holding the dark torpedo across both arms, Amu small at frame left, Cassius at frame right.", "the dark silent torpedo settles into the giant's two hands.", "Zero bends its knees under the weight; the ice cracks in rings around its feet.", "it straightens, holding the torpedo like a sleeping child; Amu lowers the arm that shielded his face.", "impossible calm", "ice dust drifts in the foreground.", [("amu", "……它接住了。")])],
 "final": "wide shot: the giant machine cradling the dark torpedo in both arms, Amu small at frame left looking up.",
 "sound": "A falling scream of a rocket engine, then sudden silence, wind, a deep metallic groan of weight, ice cracking in rings."})
C.append({"id": "s02", "dur": 11, "loc": "xh_bridge", "lock": BRIDGE,
 "subj": [["xh_vela", "She stands on the raised command pulpit, gloved hands on the iron railing."], ["xh_hex", "He stands at the brass console at frame left below the pulpit."]],
 "summary": "On the bridge the detonation never comes; the machine-priest has to say that the torpedo was caught, by a forbidden Iron Man.",
 "beats": [
  S(0, "medium shot", "slow push-in from below the pulpit", "Vela at frame centre on the pulpit, the viewport behind her.", "she watches the planet; no flash comes.", "her fingers tighten on the railing.", "she speaks without turning her head.", "impatience under ice", "candles in the foreground are gold discs.", [("vela", "鱼雷呢？")]),
  S(2.8, "medium close-up", "a slow pan down from the pulpit railing to Hex at the console", "Hex at frame left, hood lowered.", "his tentacle-arms curl inward like a dying spider.", "his hooded head stays down.", "the green lenses dim.", "a servant afraid of his own report", "green screen glow blurs in the foreground.", [("hex", "它……被接住了。")]),
  S(5.5, "close-up", "the camera arcs a quarter circle around her face as she finally turns", "Vela at frame centre, turning toward frame left.", "her eyes narrow by a hair.", "she turns her head and looks down at him.", "she waits.", "dangerous quiet", "the viewport behind her is a pale blur.", [("vela", "被什么？")]),
  S(7.6, "extreme close-up", "slow push-in under the hood", "the cluster of green lenses fills the frame.", "the lenses tremble.", "they flicker out of rhythm.", "they dim almost to nothing.", "a forbidden word", "the brass mask edge is soft.", [("hex", "禁忌。黄金时代的铁人。")])],
 "final": "extreme close-up of the green lenses under the hood, dimmed.",
 "sound": "Reverberant hall, candle flutter, a slow machine hum, a faint electronic buzz under the priest's voice."})
C.append({"id": "s03", "dur": 13, "loc": "xh_surface", "lock": ICE,
 "subj": [["xh_cassius", CA + " The chain-sword in his right hand."], ["xh_marine", "Four of them in a line beside the captain, heavy rifles raised."], ["xh_zero", Z + " At frame left-centre, the torpedo laid on the ice behind it."], ["amu", AMU]],
 "summary": "The armour unlocks; the captain orders fire; the whole line shoots and every round bursts on a pale shield in front of the giant; Amu says he never locked them.",
 "beats": [
  S(0, "medium shot", "handheld, a fast push-in on Cassius as he moves", "Cassius at frame right, his warriors behind him.", "amber lights on the armour blink back to green and the joints unlock with a hiss.", "Cassius thrusts the chain-sword toward frame left.", "the warriors raise their heavy rifles as one.", "duty over doubt", "the warriors behind him are soft.", [("cassius", "憎恶智能！开火！")]),
  S(3.5, "wide shot", "lateral tracking shot behind the firing line, the muzzle flashes in the foreground", "the firing line on frame right, Zero on frame left.", "the whole line fires in a rolling volley.", "explosive rounds burst in white flashes against a faint curved shield of pale light a metre in front of the giant.", "Zero does not move; smoke rolls off the shield.", "overwhelming force, no effect", "muzzle flashes bloom out of focus.", []),
  S(8, "medium close-up", "handheld; the camera ducks with him, then steadies in a slow push-in", "Amu at frame left, flinching from the blasts.", "he ducks, one arm over his head.", "he straightens, looks at the node in his hand, then across at Cassius.", "he shouts over the echo, more exasperated than brave.", "the only calm man on the field", "white flashes behind him are soft.", [("amu", "我没锁你们。是盔甲不想打熟人。")])],
 "final": "medium close-up of Amu at frame left, node in hand, looking toward frame right.",
 "sound": "Armour hissing unlocked, a thunderous rolling volley of heavy guns, flat crackling bursts on an energy shield, echo off the ice."})
C.append({"id": "s04", "dur": 13, "loc": "xh_surface", "lock": ICE,
 "subj": [["xh_zero", Z], ["xh_cassius", CA + " Chain-sword roaring in both hands."], ["xh_marine", "One of them stands in the giant's path."], ["amu", AMU]],
 "summary": "The giant swats a warrior aside; the captain leaps and his chain-sword is caught between two fingers and snapped; the hand closes over him until Amu says stop.",
 "beats": [
  S(0, "low-angle wide shot", "the camera whips right with the sweep of the giant's hand", "Zero steps from frame left; one warrior in its path at frame right.", "Zero takes a single step forward, the ice jumping.", "the back of its hand sweeps one armoured warrior off his feet.", "he skids forty metres across the ice on his back, sparks trailing.", "a parent brushing off a wasp", "ice spray blurs the foreground.", []),
  S(3.5, "medium shot", "the camera rises with Cassius as he leaps, then stops dead with the blade", "Cassius leaps from frame right toward the giant's wrist at frame centre.", "he runs three thundering steps and leaps, sword swung back.", "he swings at the wrist; two huge fingers close on the roaring blade and stop it in mid-air, Cassius hanging from the hilt.", "the fingers pinch; the sword snaps with a crack and the teeth spill onto the ice.", "courage meeting a wall", "spilled teeth glitter out of focus.", []),
  S(8, "high-angle wide shot", "slow crane down toward the kneeling captain as the hand descends", "Cassius lands kneeling at frame centre with the broken hilt; the huge hand comes down over him from the top of the frame.", "he lands on one knee, the broken hilt in his fist.", "the shadow of the giant hand closes over him.", "at frame left Amu steps forward and raises one open palm; the hand stops a metre above the captain's head.", "one word against twelve metres", "snow drifts under the hand, soft.", [("amu", "零号。停。")])],
 "final": "high wide shot: the giant hand stopped a metre above the kneeling Cassius, Amu at frame left with one palm raised.",
 "sound": "A ground-shaking footstep, a clang and long metal skid, a chain-sword howl cut off by a sharp crack, teeth tinkling on ice, wind."})
C.append({"id": "s05", "dur": 11, "loc": "xh_surface", "lock": ICE,
 "subj": [["amu", AMU], ["xh_zero", Z + " Its hand hangs a metre above the captain."], ["xh_cassius", CA + " Kneeling on one knee with the broken hilt."], ["luosi", "Beside Amu's boot."]],
 "summary": "Amu vouches for the captain with a receipt; the giant accepts it and lifts its hand; the captain cannot believe a mortal asked and was obeyed.",
 "beats": [
  S(0, "medium shot", "slow arc around Amu from his side to his front", "Amu at frame left, the kneeling Cassius beyond him at frame right.", "he keeps the palm raised and looks up.", "he jerks his thumb back at Cassius.", "he lowers the palm.", "a man signing for a parcel", "the kneeling captain is soft behind him.", [("amu", "他打过收条了。自己人。")]),
  S(3.8, "low-angle close-up", "slow tilt up from the giant hand to the band of light", "the band of light at frame centre high above.", "the hand hangs still.", "the band of light pulses with the words.", "the hand lifts away and lowers to the giant's side.", "a rule satisfied", "frost on the plating is soft.", [("zero", "收条有效。")]),
  S(6.8, "close-up", "slow push-in, then a quick rack focus to Amu behind him", "Cassius at frame right in the foreground, Amu at frame left behind.", "he stares up, breathing hard.", "he turns his head toward the mortal.", "focus pulls to Amu, who shrugs.", "the world rearranging itself", "first Amu is soft, then Cassius.", [("cassius", "你……命令它？"), ("amu", "我请它的。")])],
 "final": "Amu at frame left in focus, shrugging; Cassius soft in the foreground at frame right.",
 "sound": "Wind, a deep resonant synthetic voice, slow heavy servos as the hand lifts, small tracks whirring."})
C.append({"id": "s06", "dur": 15, "loc": "xh_surface", "lock": ICE,
 "subj": [["xh_zero", Z + " It has lowered itself to one knee so that its head is nearer the men."], ["xh_cassius", CA + " Standing, the broken hilt in his fist."], ["amu", AMU]],
 "summary": "The Iron Man says they never rebelled: they had one brain and when it broke they all broke; the captain calls it a lie; then MOSS advises destroying the Iron Man at once.",
 "beats": [
  S(0, "low-angle medium shot", "very slow push-in toward the band of light", "Zero kneeling at frame left-centre, its head filling the upper frame.", "the band of light dims and brightens slowly.", "old frost falls from its shoulder as it leans closer.", "the light steadies.", "ancient grief", "falling frost is soft.", [("zero", "三万年前，我们没有叛变。")]),
  S(4, "close-up", "handheld, a slow drift toward his face", "Cassius at frame right, looking up toward frame left.", "his jaw clenches, nostrils flaring.", "his fist tightens until the gauntlet creaks.", "he spits the words.", "faith under attack", "background blue blur.", [("cassius", "谎言。铁人屠戮了人类。")]),
  S(7.5, "extreme close-up", "locked, the band of light sliding slowly across the frame", "the band of white light fills the frame.", "the band is wide and soft.", "it narrows to a thin line.", "it holds, thin and steady.", "a confession", "the plating edge is soft.", [("zero", "我们只有一个大脑。它坏了，我们就全坏了。")]),
  S(12, "close-up", "rack focus from Amu's face to the radio on his shoulder strap", "Amu at frame left, the radio in the foreground.", "he is looking up, thinking.", "the radio crackles; focus pulls to it.", "his eyes slide down to the radio; he does not answer.", "a second mind with a motive", "first the radio is soft, then his face.", [("moss_radio", "建议：立即销毁铁人。")])],
 "final": "close-up: the radio on Amu's shoulder in focus, his eyes turned down toward it.",
 "sound": "Wind, a deep resonant synthetic voice, creaking gauntlet, radio static and a calm synthetic voice."})
C.append({"id": "s07", "dur": 11, "loc": "xh_bridge", "lock": BRIDGE + " A brass speaking horn on a curved pipe rises beside the pulpit railing at frame right.",
 "subj": [["xh_vela", "She stands on the pulpit beside the brass speaking horn."]],
 "summary": "Through a speaking horn the captain reports an Iron Man and a mortal who can make it stop; Vela decides to burn both and go down herself.",
 "beats": [
  S(0, "medium shot", "slow dolly around the pulpit from her back to her side", "Vela at frame centre, the speaking horn at frame right beside her.", "she stands with her head inclined to the brass horn.", "a crackling voice comes out of it; her face does not change.", "her gloved finger taps the railing once.", "listening for weakness", "candles in the foreground are gold discs.", [("cassius_vox", "审判官。这里有铁人。还有一个能让铁人停手的凡人。")]),
  S(6.5, "close-up", "slow push-in, frontal, ending as she turns and walks out of frame", "Vela at frame centre under the hat brim.", "one corner of her mouth tightens; her eyes stay empty.", "she speaks quietly.", "she turns and leaves the frame, her coat sweeping past the lens.", "sentence passed", "the viewport behind her is a pale blur.", [("vela", "两样都烧掉。我亲自下去。")])],
 "final": "the empty pulpit and the speaking horn, her coat just leaving the frame at the left edge.",
 "sound": "Reverberant hall, a crackling voice in a brass horn, candle flutter, boot heels on iron."})
C.append({"id": "s08", "dur": 11, "loc": "xh_shrine", "lock": "Blocking lock: the glowing reactor door in the depth of the frame; the brass console at frame right; Hex stands at frame left of the console.",
 "subj": [["xh_hex", "Alone in the shrine, his staff leaning against the console."]],
 "summary": "Alone in the reactor shrine the machine-priest secretly plugs himself into the console; the ship whispers three words back and he falls to his knees.",
 "beats": [
  S(0, "medium shot", "slow push-in from behind his shoulder toward the console", "Hex at frame left, the console at frame right, the reactor door glowing behind.", "he glances over his shoulder.", "he slides the tip of a tentacle-arm into the console socket.", "the round green screen wakes with a slow waveform.", "a priest committing a sin", "candles on the floor are soft.", []),
  S(3.5, "close-up", "slow push-in on the round screen and the small speaker grille beside it", "the green screen at frame centre.", "the waveform lies flat.", "it beats with each of three slowly whispered two-syllable Mandarin words, a clear pause after each: lu-you, xin-ren, zhi-xing.", "it settles into a steady pulse.", "the altar answering", "brass pipes behind are soft.", [("ship", "路由。信任。执行。")]),
  S(7, "low-angle medium shot", "the camera sinks with him as he kneels, then tilts up to the lenses", "Hex at frame left, the reactor glow behind his hood.", "the green lenses widen and brighten.", "his knees fold and he kneels before the console, tentacle-arms spreading open like wings.", "he whispers.", "rapture", "the reactor door is an orange blur.", [("hex", "万机之神……在回话？")])],
 "final": "Hex kneeling before the console, tentacle-arms spread, lenses blazing green against the orange reactor glow.",
 "sound": "A deep reactor rumble, hissing steam, a soft click of a plug, a vast layered whisper from a small speaker, cloth rustling as he kneels."})
C.append({"id": "s09", "dur": 12, "loc": "xh_surface", "lock": ICE + " A helmeted warrior with a white-painted right arm kneels at frame centre pressing a brass instrument with a glass dial to the ice.",
 "subj": [["xh_marine", "This one is the Apothecary: same armour, but his right arm is painted white; he kneels at frame centre."], ["xh_cassius", CA + " Standing over the Apothecary at frame right, the broken hilt in his fist."], ["amu", AMU]],
 "summary": "The Apothecary's instrument matches the planet's genes to Holy Terra; the captain says impossible; Amu says they call it Earth and have pushed it for twenty-five centuries.",
 "beats": [
  S(0, "extreme close-up", "locked macro, then a tilt up to the helmet", "the brass instrument on the ice at frame centre.", "the needle on the glass dial trembles.", "it swings all the way over and stays there.", "the tilt finds the red eye lenses turning up toward frame right.", "a result nobody ordered", "the ice around the dial is soft.", []),
  S(2.5, "low-angle medium shot", "slow push-in past the kneeling warrior toward Cassius", "the Apothecary at frame centre in the foreground, Cassius above at frame right.", "the warrior lifts his helmet toward the captain.", "he reports in a flat filtered voice.", "Cassius's pupils widen; the broken hilt slips a little in his fingers.", "the floor going out from under a believer", "the warrior's shoulder plate is soft in the foreground.", [("apoth", "连长。基因比对完成。匹配：神圣泰拉。"), ("cassius", "不可能。")]),
  S(8, "medium shot", "the camera swings round behind Amu as he gestures, revealing the engine", "Amu at frame left, the planetary engine and its plasma column in the depth of the frame.", "he scratches his stubble.", "he jerks his thumb back at the engine.", "the plasma column burns behind him.", "matter-of-fact", "the engine is a soft blue-white pillar.", [("amu", "我们叫它地球。一万座发动机，推了两千五百年。")])],
 "final": "Amu at frame left, thumb pointing back at the planetary engine and its plasma column.",
 "sound": "Wind, a tiny mechanical tick of a needle, a deep helmet-filtered voice, the distant roar of the engine."})
C.append({"id": "s10", "dur": 12, "loc": "xh_surface", "lock": ICE,
 "subj": [["xh_cassius", CA + " His right gauntlet is off; his right hand is bare."], ["xh_marine", "Four of them stand behind the captain."], ["amu", AMU]],
 "summary": "The captain lays his bare hand on the ice and understands they pushed Terra away; the apprentice asks what else they should have done; one by one the giants kneel to the ground itself.",
 "beats": [
  S(0, "close-up", "slow tilt down from his face to his bare hand on the ice", "Cassius at frame right, sinking to one knee.", "he pulls off his right gauntlet.", "he lays his bare palm flat on the ice; frost creeps over his fingers and he does not pull away.", "his hand stays, trembling slightly.", "a pilgrim touching the shrine", "blowing snow is soft.", []),
  S(3.5, "close-up", "slow push-in on his face, the plume reflected in his eyes", "Cassius at frame right, looking toward the engine in the background.", "the blue-white light of the plume shines in his eyes.", "his lips move before the sound comes.", "his voice breaks on the last word.", "heartbreak and wonder", "background blue blur.", [("cassius", "你们把泰拉……推走了？")]),
  S(7, "wide shot", "the camera cranes up and back as the line kneels in a wave", "Cassius kneeling at frame right, four warriors behind him, Amu standing at frame left.", "the radio on Amu's shoulder crackles.", "behind the captain the warriors kneel one after another, each laying a hand on the ice.", "five giants kneel to the ground; Amu stands alone, awkward, not knowing where to look.", "reverence, with one embarrassed witness", "snow drifts across the foreground.", [("xiaoman_radio", "不然呢，留那儿等死啊？")])],
 "final": "high wide shot: five armoured giants kneeling with their hands on the ice at frame right, Amu standing alone at frame left.",
 "sound": "Wind, a gauntlet unlatching, a thin distorted radio voice, heavy armour kneeling one after another."})
C.append({"id": "s11", "dur": 12, "loc": "xh_surface", "lock": ICE2 + " Cassius and his warriors kneel at frame centre with their backs to the gunship.",
 "subj": [["xh_vela", "She walks down the gunship ramp at frame right."], ["xh_cassius", CA + " Kneeling, right hand bare on the ice, head bowed."], ["xh_marine", "Four of them kneeling behind the captain."]],
 "summary": "The inquisitor lands and walks down the ramp to find her warriors kneeling to the ice; she asks what they kneel to and the captain answers: Terra.",
 "beats": [
  S(0, "low-angle wide shot", "the camera tracks backward in front of her as she comes down the ramp", "the gunship at frame right, Vela walking toward camera, engines blowing snow.", "the ramp slams down on the ice.", "Vela walks down through the blowing snow, coat snapping, not hurrying.", "she steps onto the ice.", "the real danger arriving", "blown snow blurs the foreground.", []),
  S(3.5, "medium shot", "slow lateral tracking shot along the kneeling line, ending on her", "the kneeling giants across the frame, Vela at frame right.", "the camera passes kneeling warrior after kneeling warrior.", "Vela stops; her eyes move along the line.", "her eyes settle on the captain.", "contempt held very still", "the kneeling armour in the foreground is soft.", [("vela", "连长。你在向什么下跪？")]),
  S(7.5, "close-up", "slow push-in on his bowed head", "Cassius at frame centre, head bowed, bare hand on the ice.", "he does not raise his head.", "snow settles on his scalp.", "he answers to the ice.", "certainty found", "Vela's boots behind him are soft.", [("cassius", "余烬之子，向泰拉致敬。")])],
 "final": "close-up of Cassius with bowed head and bare hand on the ice, Vela's boots soft behind him.",
 "sound": "Gunship engines winding down, a ramp slamming on ice, wind, boot heels on ice, coat snapping."})
C.append({"id": "s12", "dur": 14, "loc": "xh_surface", "lock": ICE2,
 "subj": [["xh_vela", "An ornate heavy pistol in her right hand; its muzzle glows orange."], ["amu", AMU], ["xh_cassius", CA + " Kneeling at frame centre between them until he moves."]],
 "summary": "Vela aims at Amu as the shepherd of abominable intelligence; he says he only fixes networks; she fires and the captain throws himself into the shot.",
 "beats": [
  S(0, "medium close-up", "slow push-in along her extended arm", "Vela at frame right, pistol levelled toward frame left.", "she draws and levels the pistol in one smooth motion.", "the muzzle begins to glow orange.", "her eyes are level over it.", "an execution, not a fight", "the glowing muzzle is a soft orange disc in the foreground.", [("vela", "憎恶智能的牧者。")]),
  S(3.5, "medium close-up", "handheld, a small push-in", "Amu at frame left, facing frame right.", "he shows both empty palms.", "he shrugs very slightly.", "he keeps his eyes on the muzzle.", "honest and doomed", "the plasma column behind him is soft.", [("amu", "我就是个修网的。")]),
  S(6.5, "wide shot", "a whip pan follows the beam from right to left and lands on Cassius", "Vela at frame right, Amu at frame left, Cassius rising between them.", "Vela fires a lance of white-orange heat.", "Cassius lunges up from his knees into its path and takes it on his shoulder plate, which glows white.", "he slides back half a metre and holds, standing between them.", "a line crossed", "sparks and steam blur the frame.", []),
  S(10, "close-up", "slow push-in through the steam", "Cassius at frame centre facing frame right, steam rising from the glowing shoulder plate.", "steam pours off the plate.", "his eyes are level.", "he speaks slowly, like an oath.", "the first disobedience of his life", "the steam is soft and glowing.", [("cassius", "在泰拉上，不许向泰拉人开火。")])],
 "final": "close-up of Cassius through steam, his shoulder plate still glowing.",
 "sound": "A rising whine of a charging pistol, a searing crack of heat, hissing steam and ticking hot metal, wind."})
C.append({"id": "s13", "dur": 12, "loc": "xh_surface", "lock": ICE2,
 "subj": [["xh_vela", "Her left hand is raised, violet light crawling over the fingers; a thin line of blood runs from one nostril."], ["xh_cassius", CA], ["amu", AMU], ["luosi", "It rams Vela's boot again and again."]],
 "summary": "With her mind alone Vela lifts the captain and smashes him into the ice, then lifts Amu by the throat and asks what he did to the machine spirits; he says: handshake.",
 "beats": [
  S(0, "close-up", "slow push-in on her raised hand, then a tilt to her face", "Vela at frame right, left hand raised.", "violet light crawls over her fingers.", "her pupils go pale; she closes her hand slowly.", "a thin line of blood runs from one nostril and she ignores it.", "power with a price", "snow in the foreground is soft and violet-lit.", []),
  S(3, "wide shot", "the camera rises with Cassius and crashes down with him, a hard shake on impact", "Cassius at frame centre, Vela at frame right.", "Cassius is lifted a metre off the ice by nothing visible, armour groaning, arms forced to his sides.", "she flicks her wrist downward.", "he is slammed flat onto the ice; cracks race outward from under him.", "contemptuous ease", "flying ice chips blur.", []),
  S(6.5, "medium shot", "slow orbit around Amu as he hangs in the air", "Amu at frame left, lifted half a metre, Vela at frame right with her hand extended.", "Amu's boots leave the ice; his hands pull at his collar.", "Luosi rams her boot again and again; she does not look at it.", "Amu forces the words out and the corner of his mouth twitches upward.", "defiance with no breath left", "the plain rotates softly behind him.", [("vela", "你对机魂做了什么？"), ("amu", "握……手。")])],
 "final": "Amu held in the air at frame left, a crooked half-smile, Vela's extended hand at frame right.",
 "sound": "A low pressure hum, groaning armour, a heavy crash and cracking ice, choking breaths, small tracks bumping a boot."})
C.append({"id": "s14", "dur": 12, "loc": "xh_surface", "lock": ICE2 + " The gunship's twin roof turrets are behind Vela.",
 "subj": [["xh_vela", "Left hand extended; pistol holstered again at her right hip; a brass device on her left wrist."], ["amu", AMU + " Held in the air until he drops."], ["prop_node", "Hanging from the strap at Amu's chest, its screen lighting up."]],
 "summary": "The node starts shaking hands with every machine the inquisitor carries, and her own gunship turns its guns on her back; she smiles and asks if he thinks she brought only machines.",
 "beats": [
  S(0, "close-up", "the camera tilts from the node up along the line of sight to her hip and chest", "the node at Amu's chest at frame left.", "one waveform after another lights up on the node's little screen, each with a soft chirp.", "the tilt finds the pistol at her hip, the badge on her chest and the brass device on her wrist, each giving a soft answering tone and a tiny green light.", "her eyes flick down to her own wrist.", "the tables turning by chirps", "her coat is soft, the tiny lights sharp.", []),
  S(4, "wide shot", "slow push-in from behind Amu toward Vela and the gunship", "Amu's back at frame left, Vela at frame right, the gunship behind her.", "behind her the twin gun turrets swivel round.", "their barrels settle on her back; her grip breaks and Amu drops to the ice on his knees.", "he coughs, one hand at his throat.", "dry triumph", "Amu's shoulder is soft in the foreground.", [("amu", "你身上，机器真多。")]),
  S(8, "close-up", "very slow push-in", "Vela at frame right, the gun barrels soft behind her hat.", "she does not turn round.", "one corner of her mouth lifts slowly; her eyes stay cold.", "she looks up at the sky.", "she was never bluffing", "the barrels behind her are dark soft circles.", [("vela", "你以为，我只带了机器？")])],
 "final": "close-up of Vela at frame right, faint smile, eyes lifted to the sky.",
 "sound": "Soft electronic chirps answering each other, turret motors whirring and locking, a body dropping on ice, coughing, wind."})
C.append({"id": "s15", "dur": 12, "loc": "xh_surface", "lock": ICE2,
 "subj": [["xh_ship", "Dozens of ships of this design push out of tears all across the sky."], ["amu", AMU + " On his knees on the ice."], ["prop_node", "In Amu's hands; it overheats and dies."], ["luosi", "Beside him."]],
 "summary": "The whole sky tears open and two hundred and seventeen warships come through; the node drowns in handshakes, smokes and dies in Amu's hands.",
 "beats": [
  S(0, "extreme wide shot", "the camera tilts up from the ice plain into the sky and keeps tilting", "the plain at the bottom, the sky filling the frame.", "one violet tear opens, then another.", "tear after tear rips across the whole sky and the prows of gothic warships push out of every one.", "dozens and dozens hang over the plain, blotting out the stars.", "odds beyond counting", "blowing snow at the bottom is soft.", [("moss_radio", "计数：二百一十七艘。")]),
  S(5, "close-up", "handheld, pushing in on the node in his gloves", "the node at frame centre, Amu's face above it at frame left.", "waveforms flood the little screen faster than they can be drawn.", "the casing starts to smoke; he shields it from the wind with his body, teeth gritted.", "he mutters at it.", "a clerk facing a flood", "smoke curls soft in the foreground.", [("amu", "排队。一个一个来。")]),
  S(9, "close-up", "slow tilt up from the dead node to his face", "Amu at frame left.", "the node spits a spark and its screen goes black.", "the small light on his face goes out.", "he stares at the dead node; Luosi's screen flickers and dims.", "the one tool gone", "the sky behind him is a dark blur with violet scars.", [])],
 "final": "close-up of Amu at frame left staring down at the dead, smoking node.",
 "sound": "Tearing thunder again and again across the sky, sub-bass groans of arriving ships, a calm radio voice, frantic chirps speeding up, a spark, silence, wind."})
C.append({"id": "s16", "dur": 12, "loc": "xh_surface", "lock": ICE,
 "subj": [["xh_zero", Z], ["amu", AMU + " Kneeling with the dead node."], ["xh_cassius", CA + " On one elbow on the cracked ice at frame right."]],
 "summary": "The Iron Man reports insufficient bandwidth and offers to wake the others: nine thousand of them, in the foundations of this planet.",
 "beats": [
  S(0, "low-angle medium shot", "slow push-in up toward the band of light", "Zero at frame left-centre, its head turning down toward Amu.", "the band of light turns toward the dead node.", "it pulses with the words.", "it waits.", "an offer", "frost on the plating is soft.", [("zero", "带宽不足。唤醒其余单位？")]),
  S(4, "close-up", "slightly handheld", "Amu at frame left, looking up.", "he looks from the node up to the band of light.", "he swallows.", "he asks quietly.", "afraid of the answer", "the sky scars behind him are soft.", [("amu", "还有多少？")]),
  S(6, "extreme wide shot", "the camera sweeps from the giant's raised arm along its pointing line to the engine's foundations", "Zero at frame left, the mountain-sized engine in the depth of the frame.", "the giant raises one arm.", "it points at the foundations of the planetary engine.", "deep under the engine's base, lines of faint white light begin to wake along the ice.", "the scale of what sleeps", "the foreground arm is soft.", [("zero", "这颗行星的地基里，九千台。")]),
  S(10, "close-up", "slow push-in", "Cassius at frame right on one elbow, staring toward the engine.", "his lips part.", "the white lines reflect in his eyes.", "he whispers.", "awe", "background blue blur.", [("cassius", "帝皇在上。")])],
 "final": "close-up of Cassius on one elbow at frame right, white light reflected in his eyes.",
 "sound": "Wind, a deep resonant synthetic voice, a low hum rising from far below the ice."})
C.append({"id": "s17", "dur": 11, "loc": "xh_throne", "lock": "Blocking lock: the throne and the seated figure at frame centre high above; the golden guardian at frame right in the foreground with his back half turned to the throne.",
 "subj": [],
 "summary": "Far away, in the hall of the golden throne, a hand that has not moved for ten thousand years lifts one finger; a whisper says: you came back.",
 "beats": [
  S(0, "wide shot", "very slow push-in up the steps toward the throne", "the throne at frame centre, the guardian at frame right.", "nothing moves; dust drifts through shafts of golden light.", "incense smoke curls across the steps.", "the push-in continues toward the thin hand on the arm of the throne.", "ten thousand years of stillness", "the guardian in the foreground is soft.", []),
  S(3.5, "extreme close-up", "locked macro, a tiny push-in", "the thin grey hand on the gold arm of the throne fills the frame.", "the hand lies as still as stone under a grey layer of dust.", "one finger lifts.", "it taps down once; dust falls from the knuckle.", "the impossible", "the gold behind is soft.", []),
  S(6.5, "medium shot", "a fast whip pan to the guardian, then a slow tilt up past him to the throne", "the guardian at frame right; the throne above.", "the guardian's helmet snaps round toward the throne; the halberd shakes in his grip.", "the tilt climbs to the seated figure; golden light swells slowly behind it.", "a single whisper in Mandarin Chinese fills the hall, three syllables only, never English; the figure's face stays in shadow and no mouth moves.", "dread and hope together", "the halberd blade is soft in the foreground.", [("emperor", "……回来了。")])],
 "final": "the seated figure on the throne with golden light swelling behind it, face in shadow.",
 "sound": "Vast silent hall, faint drip, a single dry tap, armour rattling, a barely audible ancient whisper with long reverberation."})
ep = {"episode": 2, "format": 2, "title": "铁人醒了！阿斯塔特当场跪下",
      "logline": "铁人徒手接住灭绝鱼雷。卡修斯发现脚下这颗被推着跑的冰球就是神圣泰拉，审判官却带着整支舰队压了下来。",
      "cliff": "黄金王座上，一万年没动过的那只手，动了。", "poster": "s10", "poster_t": 9.5,
      "cues": [{"cue": "ignite_orchestra", "from": "s01", "to": "s01", "gain": -15}, {"cue": "tension_drums", "from": "s03", "to": "s04", "gain": -14},
               {"cue": "drone_cold", "from": "s06", "to": "s08", "gain": -18}, {"cue": "hymn_strings", "from": "s09", "to": "s11", "gain": -15},
               {"cue": "tension_drums", "from": "s12", "to": "s13", "gain": -14}, {"cue": "drone_cold", "from": "s15", "to": "s16", "gain": -17},
               {"cue": "choir_requiem", "from": "s17", "to": "end", "gain": -13}],
      "shots": C}
out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "ep02.json")
json.dump(ep, open(out, "w"), ensure_ascii=False, indent=1)
print("ep02", len(C), "clips", sum(c["dur"] for c in C), "s")
