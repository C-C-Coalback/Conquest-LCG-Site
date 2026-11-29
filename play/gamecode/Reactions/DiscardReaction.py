from .DiscardReactionsIndividual import *

async def resolve_discard_reaction(self, name, game_update_string, primary_player, secondary_player):
    chosen_discard = int(game_update_string[1])
    pos_discard = int(game_update_string[2])
    reaction = self.reactions_needing_resolving[0]
    current_reaction = reaction.get_reaction_name()
    if name != self.reactions_needing_resolving[0].get_player_resolving_reaction():
        return None
    if current_reaction == "Sathariel the Invokator":
        await sathariel_the_invokator(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction)
    elif current_reaction == "Saint Erika":
        await saint_erika(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction)
    elif current_reaction == "Canoptek Scarab Swarm":
        await canoptek_scarab_swarm(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction)
    elif current_reaction == "Doom Scythe Invader":
        await doom_scythe_invader(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction)
    elif current_reaction == "Parasite of Mortrex":
        await parasite_of_mortrex(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction)
    elif current_reaction == "Bloodied Kabal":
        await bloodied_kabal(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction)
    elif current_reaction == "Scavenging Run":
        await scavenging_run(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction)
    elif current_reaction == "Klan Totem":
        await klan_totem(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction)
    elif current_reaction == "Holy Sepulchre":
        await holy_sepulchre(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction)
    elif current_reaction == "Ghost Ark of Orikan":
        await ghost_ark_of_orikan(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction)
    elif current_reaction == "Endless Legions":
        await endless_legions(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction)
    elif current_reaction == "Impulsive Loota Reserve" or current_reaction == "Impulsive Loota In Play":
        await impulsive_loota_reserve(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction)
    elif current_reaction == "Leviathan Hive Ship":
        await leviathan_hive_ship(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction)
    elif current_reaction == "Scavenging Kroot Rider":
        await scavenging_kroot_rider(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction)
    elif current_reaction == "Commander Shadowsun discard":
        await commander_shadowsun_discard(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction)
    elif current_reaction == "The Dance Without End":
        await the_dance_without_end(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction)
    elif current_reaction == "Optimized Protocol":
        await optimized_protocol(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction)
    elif current_reaction == "Seething Mycetic Spore":
        await seething_mycetic_spore(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction)
    elif current_reaction == "Hive Ship Tendrils":
        await hive_ship_tendrils(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction)
    elif current_reaction == "Spreading Genestealer Brood":
        await spreading_genestealer_brood(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction)
    elif current_reaction == "Sweep Attack":
        await sweep_attack(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction)
    elif current_reaction == "Clearing the Path":
        await clearing_the_path(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction)