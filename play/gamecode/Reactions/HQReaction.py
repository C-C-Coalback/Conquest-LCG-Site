from .HQReactionsIndividual import *

async def resolve_hq_reaction(self, name, game_update_string, primary_player, secondary_player):
    planet_pos = -2
    unit_pos = int(game_update_string[2])
    reaction = self.reactions_needing_resolving[0]
    current_reaction = reaction.get_reaction_name()
    player_owning_card = self.p1
    if game_update_string[1] == "2":
        player_owning_card = self.p2
    if current_reaction == "Power from Pain":
        await power_from_pain(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Nullify":
        await nullify(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Shrieking Exarch":
        await shrieking_exarch(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Obedience":
        await obedience(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Shrieking Basilisk":
        await shrieking_basilisk(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Seraphim Superior Allegra":
        await seraphim_superior_allegra(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Crushing Blow":
        await crushing_blow(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Decayed Gardens":
        await decayed_gardens(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Burst Forth":
        await burst_forth(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Tunneling Mawloc":
        await tunneling_mawloc(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Order of the Crimson Oath":
        await order_of_the_crimson_oath(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Murder Cogitator":
        await murder_cogitator(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Devoted Hospitaller":
        await devoted_hospitaller(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Patron Saint":
        await patron_saint(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Erekiel Next":
        await erekiel_next(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "The Flayed Mask Surprise":
        await the_flayed_mask_surprise(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Wrathful Retribution":
        await wrathful_retribution(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Zealous Cantus":
        await zealous_cantus(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Vengeful Seraphim":
        await vengeful_seraphim(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Saint Erika":
        await saint_erika(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Hydra Flak Tank":
        await hydra_flak_tank(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Magus Harid":
        await magus_harid(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Vow of Honor":
        await vow_of_honor(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Scavenging Kroot Rider":
        await scavenging_kroot_rider(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Imperial Fists Devastators":
        await imperial_fists_devastators(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Pain Crafter":
        await pain_crafter(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Frontier World Egulth":
        await frontier_world_egulth(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Caldera":
        await caldera(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Shadowed Thorns Venom":
        await shadowed_thorns_venom(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Cult of Khorne Attachment":
        await cult_of_khorne_attachment(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Cult of Khorne":
        await cult_of_khorne(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Tomb Blade Squadron":
        await tomb_blade_squadron(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Defense Battery":
        await defense_battery(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Beasthunter Wyches":
        await beasthunter_wyches(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Wrathful Dreadnought":
        await wrathful_dreadnought(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Citadel of Vamii":
        await citadel_of_vamii(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Da Swoopy":
        await da_swoopy(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Advocator of Blood":
        await advocator_of_blood(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Castellan Crowe":
        await castellan_crowe(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "The Emperor's Retribution":
        await the_emperors_retribution(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Steadfast Sword Brethren":
        await steadfast_sword_brethren(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Willing Submission":
        await willing_submission(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Run Down":
        await run_down(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Deathskull Lootas":
        await deathskull_lootas(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)
    elif current_reaction == "Emergent Cultists":
        await emergent_cultists(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction)