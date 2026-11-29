from .PlanetsReactionsIndividual import *


async def resolve_planet_reaction(self, name, game_update_string, primary_player, secondary_player):
    chosen_planet = int(game_update_string[1])
    reaction = self.reactions_needing_resolving[0]
    current_reaction = reaction.get_reaction_name()
    num, planet_pos, unit_pos = self.reactions_needing_resolving[0].get_position_unit_triggering()
    if current_reaction == "Blackmane's Hunt":
        await blackmanes_hunt(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Exploratory Drone":
        await exploratory_drone(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "The Emperor's Retribution":
        await the_emperors_retribution(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Shadow Hunt":
        await shadow_hunt(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Aun'Len":
        await aunlen(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Tras the Corrupter":
        await tras_the_corrupter(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Liatha's Retinue":
        await liathas_retinue(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Navida Prime Commit":
        await navida_prime_commit(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Burgeoning Incubation":
        await burgeoning_incubation(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Subject W-808" or current_reaction == "Subject W-808 BLD":
        await subject_w_808(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Catatonic Pain":
        await catatonic_pain(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Vamii Industrial Complex":
        await vamii_industrial_complex(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Interceptor Squad":
        await interceptor_squad(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Heralding Cherubim":
        await heralding_cherubim(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Undying Saint":
        await undying_saint(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Dark Allegiance":
        await dark_allegiance(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "The Flayed Mask":
        await the_flayed_mask(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Vior'la Sept":
        await viorla_sept(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Hive Fleet Leviathan":
        await hive_fleet_leviathan(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Novokh Dynasty Burying":
        await novokh_dynasty_burying(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Leviathan Hive Ship":
        await leviathan_hive_ship(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "The Broken Sigil":
        await the_broken_sigil(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Myriad Excesses":
        await myriad_excesses(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Agra's Preachings":
        await agras_preachings(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Luring Troupe":
        await luring_troupe(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Theater of War Response":
        await theater_of_war_response(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Foresight":
        await foresight(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Wyrdboy Stikk":
        await wyrdboy_stikk(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Blood Axe Strategist":
        await blood_axe_strategist(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Banshee Assault Squad":
        await banshee_assault_squad(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Tactical Withdrawal":
        await tactical_withdrawal(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Wildrider Vyper":
        await wildrider_vyper(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Cry of the Wind":
        await cry_of_the_wind(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Heretek Inventor":
        await heretek_inventor(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Swordwind Wave Serpent":
        await swordwind_wave_serpent(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Obedience":
        await obedience(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Tomb Blade Squadron":
        await tomb_blade_squadron(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Sacaellum's Finest":
        await sacaellums_finest(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Raiding Portal":
        await raiding_portal(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Shadowed Thorns Venom":
        await shadowed_thorns_venom(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Sautekh Royal Crypt":
        await sautekh_royal_crypt(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Endless Legions":
        await endless_legions(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Reinforced Synaptic Network":
        await reinforced_synaptic_network(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Mars Pattern Hellhound":
        await mars_pattern_hellhound(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Klan Totem":
        await klan_totem(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Salvaged Battlewagon":
        await salvaged_battlewagon(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Mordatyne":
        await mordatyne(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Hive Ship Tendrils":
        await hive_ship_tendrils(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Drifting Spore Mines":
        await drifting_spore_mines(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Declare the Crusade":
        await declare_the_crusade(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Inspirational Fervor":
        await inspirational_fervor(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Ardaci-strain Broodlord":
        await ardaci_strain_broodlord(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Third Eye of Trazyn":
        await third_eye_of_trazyn(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)
    elif current_reaction == "Spore Chimney":
        await spore_chimney(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos)