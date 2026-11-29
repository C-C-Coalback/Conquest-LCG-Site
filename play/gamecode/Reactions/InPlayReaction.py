from .InPlayReactionsIndividual import *


async def resolve_in_play_reaction(self, name, game_update_string, primary_player, secondary_player):
    planet_pos = int(game_update_string[2])
    unit_pos = int(game_update_string[3])
    player_owning_card = self.p1
    if game_update_string[1] == "2":
        player_owning_card = self.p2
    reaction = self.reactions_needing_resolving[0]
    current_reaction = reaction.get_reaction_name()
    og_num, og_pla, og_pos = self.reactions_needing_resolving[0].get_position_unit_triggering()
    if name != self.reactions_needing_resolving[0].get_player_resolving_reaction():
        return None
    if current_reaction == "Power from Pain":
        await power_from_pain(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Nullify":
        await nullify(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Commander Shadowsun hand":
        await commander_shadowsun_hand(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Commander Shadowsun discard":
        await commander_shadowsun_discard(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Ku'gath Plaguefather":
        await kugath_plaguefather(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Dark Lance Raider":
        await dark_lance_raider(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "The Plaguefather's Banner":
        await the_plaguefathers_banner(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Charging Juggernaut":
        await charging_juggernaut(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Inspirational Fervor":
        await inspirational_fervor(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Beckel Commit":
        await beckel_commit(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "The Blood Pits":
        await the_blood_pits(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Excellor Commit":
        await excellor_commit(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Jalayerid Commit":
        await jalayerid_commit(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Nectavus XI Commit":
        await nectavus_xi_commit(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Patient Infiltrator":
        await patient_infiltrator(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Da Swoopy":
        await da_swoopy(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Junk Chucka Kommando":
        await junk_chucka_kommando(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Order of the Crimson Oath":
        await order_of_the_crimson_oath(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Siege Regiment Manticore":
        await siege_regiment_manticore(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Klaivex Warleader":
        await klaivex_warleader(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Prodigal Sons Disciple":
        await prodigal_sons_disciple(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Vezuel's Hunters":
        await vezuels_hunters(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Mandrake Cutthroat":
        await mandrake_cutthroat(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Deathstorm Drop Pod":
        await deathstorm_drop_pod(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Crush of Sky-Slashers":
        await crush_of_sky_slashers(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Fenrisian Wolf":
        await fenrisian_wolf(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Vengeance!":
        await vengeance(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Commander Starblaze":
        await commander_starblaze(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Ravening Psychopath":
        await ravening_psychopath(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Deathly Web Shrine":
        await deathly_web_shrine(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "The Inevitable Decay":
        await the_inevitable_decay(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Drammask Nane":
        await drammask_nane(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "The Flayed Mask Surprise":
        await the_flayed_mask_surprise(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "The Grand Plan":
        await the_grand_plan(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Wildrider Vyper":
        await wildrider_vyper(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Staff of Change":
        await staff_of_change(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Shadowed Thorns Venom":
        await shadowed_thorns_venom(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Vow of Honor":
        await vow_of_honor(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Kabalite Harriers":
        await kabalite_harriers(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Veteran Barbrus":
        await veteran_barbrus(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Thundering Wraith":
        await thundering_wraith(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Flayer Affliction":
        await flayer_affliction(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Beastmaster's Whip":
        await beastmasters_whip(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Decayed Gardens":
        await decayed_gardens(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Explosive Scarabs":
        await explosive_scarabs(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Blazing Zoanthrope":
        await blazing_zoanthrope(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Fire Prism":
        await fire_prism(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Devourer Venomthrope":
        await devourer_venomthrope(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Obedience":
        await obedience(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "8th Company Assault Squad":
        await num_8th_company_assault_squad(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Kommando Sneakaz":
        await kommando_sneakaz(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Invasive Genestealers":
        await invasive_genestealers(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Soul Grinder":
        await soul_grinder(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Wrathful Dreadnought":
        await wrathful_dreadnought(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Reclamation Pool":
        await reclamation_pool(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Psychic Zoanthrope":
        await psychic_zoanthrope(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Trapped Objective":
        await trapped_objective(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Thunderwolf Cavalry":
        await thunderwolf_cavalry(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Fire Warrior Elite":
        await fire_warrior_elite(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Tomb Blade Squadron":
        await tomb_blade_squadron(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Raiding Portal":
        await raiding_portal(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Made Ta Fight":
        await made_ta_fight(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Eldorath Starbane":
        await eldorath_starbane(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "The Blinded Princess":
        await the_blinded_princess(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Yvraine's Entourage":
        await yvraines_entourage(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Host of the Emissary":
        await host_of_the_emissary(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Yvraine":
        await yvraine(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Morkanaut Rekuperator":
        await morkanaut_rekuperator(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Runts to the Front":
        await runts_to_the_front(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Impulsive Loota In Play":
        await impulsive_loota_in_play(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Blackmane Sentinel":
        await blackmane_sentinel(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Ragnar Blackmane":
        await ragnar_blackmane(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Scorpion Striker":
        await scorpion_striker(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Tunneling Mawloc":
        await tunneling_mawloc(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Fusion Cascade Defiance":
        await fusion_cascade_defiance(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Erupting Aberrants":
        await erupting_aberrants(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Death Guard Preachers":
        await death_guard_preachers(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Rail Rifle":
        await rail_rifle(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Kroot Hounds":
        await kroot_hounds(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Luring Troupe":
        await luring_troupe(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Dark Allegiance":
        await dark_allegiance(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Erekiel Next":
        await erekiel_next(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Gue'vesa Overseer":
        await guevesa_overseer(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Farsight Vanguard" or current_reaction == "Farsight Vanguard DEFENDER":
        await farsight_vanguard(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Hydrae Stalker":
        await hydrae_stalker(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Mars Alpha Exterminator":
        await mars_alpha_exterminator(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Voidscarred Corsair":
        await voidscarred_corsair(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Dynastic Weaponry":
        await dynastic_weaponry(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Howling Exarch":
        await howling_exarch(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Arrogant Haemonculus":
        await arrogant_haemonculus(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Pain Crafter":
        await pain_crafter(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Cult of Khorne Attachment":
        await cult_of_khorne_attachment(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Cult of Khorne":
        await cult_of_khorne(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Heavy Flamer Retributor":
        await heavy_flamer_retributor(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Patron Saint":
        await patron_saint(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Wrathful Retribution":
        await wrathful_retribution(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Vengeful Seraphim":
        await vengeful_seraphim(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Zealous Cantus":
        await zealous_cantus(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Saint Erika":
        await saint_erika(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Hydra Flak Tank":
        await hydra_flak_tank(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Nahumekh":
        await nahumekh(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Frontier World Egulth":
        await frontier_world_egulth(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Caldera":
        await caldera(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Mordatyne":
        await mordatyne(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Tactical Withdrawal":
        await tactical_withdrawal(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Phoenix Attack Fighter":
        await phoenix_attack_fighter(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Shrouded Harlequin":
        await shrouded_harlequin(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Sautekh Royal Crypt Damage":
        await sautekh_royal_crypt_damage(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Sweep":
        await sweep(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Imperial Fists Siege Force":
        await imperial_fists_siege_force(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Superiority":
        await superiority(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Venomthrope Polluter":
        await venomthrope_polluter(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Commissarial Bolt Pistol":
        await commissarial_bolt_pistol(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Alaitoc Shrine":
        await alaitoc_shrine(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Cato's Stronghold":
        await catos_stronghold(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Beasthunter Wyches":
        await beasthunter_wyches(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Devoted Enginseer":
        await devoted_enginseer(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Spiritseer Erathal":
        await spiritseer_erathal(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Crushing Blow":
        await crushing_blow(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Draining Cronos":
        await draining_cronos(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Tenacious Novice Squad":
        await tenacious_novice_squad(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Eloquent Confessor":
        await eloquent_confessor(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Revered Heavy Flamer":
        await revered_heavy_flamer(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Devoted Hospitaller":
        await devoted_hospitaller(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Sanctified Bolter":
        await sanctified_bolter(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Sacred Rose Immolator":
        await sacred_rose_immolator(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Masked Hunter":
        await masked_hunter(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Shrieking Exarch":
        await shrieking_exarch(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Burst Forth":
        await burst_forth(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Standard Bearer":
        await standard_bearer(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Nocturne-Ultima Storm Bolter":
        await nocturne_ultima_storm_bolter(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Burna Boyz":
        await burna_boyz(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Blessing of Mork":
        await blessing_of_mork(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Goff Shokboyz":
        await goff_shokboyz(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Venomous Fiend":
        await venomous_fiend(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Treacherous Lhamaean":
        await treacherous_lhamaean(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Defense Battery":
        await defense_battery(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Parasite of Mortrex":
        await parasite_of_mortrex(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Third Eye of Trazyn":
        await third_eye_of_trazyn(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Dutiful Castellan":
        await dutiful_castellan(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Frenzied Wulfen":
        await frenzied_wulfen(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Prognosticator":
        await prognosticator(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Sanguinary Guard":
        await sanguinary_guard(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Advocator of Blood":
        await advocator_of_blood(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Brotherhood Justicar":
        await brotherhood_justicar(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Humanity's Shield":
        await humanitys_shield(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "The Blade of Antwyr":
        await the_blade_of_antwyr(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Castellan Crowe":
        await castellan_crowe(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Interceptor Squad":
        await interceptor_squad(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Steadfast Sword Brethren":
        await steadfast_sword_brethren(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Sanctified Aggressor":
        await sanctified_aggressor(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Inspiring Sergeant":
        await inspiring_sergeant(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Fierce Purgator":
        await fierce_purgator(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Mighty Wraithknight":
        await mighty_wraithknight(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Sweep Attack":
        await sweep_attack(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Magus Harid":
        await magus_harid(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Banner of the Ashen Sky":
        await banner_of_the_ashen_sky(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Drifting Spore Mines":
        await drifting_spore_mines(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Cry of the Wind":
        await cry_of_the_wind(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Galvax the Bloated":
        await galvax_the_bloated(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Willing Submission":
        await willing_submission(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)
    elif current_reaction == "Sicarius's Chosen":
        await sicariuss_chosen(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos)