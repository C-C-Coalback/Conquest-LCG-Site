from .HandReactionsIndividual import *


async def resolve_hand_reaction(self, name, game_update_string, primary_player, secondary_player):
    reaction = self.reactions_needing_resolving[0]
    current_reaction = reaction.get_reaction_name()
    hand_pos = int(game_update_string[2])
    if game_update_string[1] != primary_player.get_number():
        return None
    if current_reaction == "Wailing Wraithfighter":
        await wailing_wraithfighter(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction)
    elif current_reaction == "Banshee Power Sword":
        await banshee_power_sword(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction)
    elif current_reaction == "Commander Shadowsun hand":
        await commander_shadowsun_hand(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction)
    elif current_reaction == "Awakened Geomancer":
        await awakened_geomancer(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction)
    elif current_reaction == "Adaptative Thorax Swarm":
        await adaptative_thorax_swarm(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction)
    elif current_reaction == "Magus Harid":
        await magus_harid(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction)
    elif current_reaction == "Seething Mycetic Spore":
        await seething_mycetic_spore(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction)
    elif current_reaction == "The Dance Without End":
        await the_dance_without_end(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction)
    elif current_reaction == "Inquisitor Caius Wroth":
        await inquisitor_caius_wroth(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction)
    elif current_reaction == "Cegorach's Jesters":
        await cegorachs_jesters(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction)
    elif current_reaction == "Elusive Escort":
        await elusive_escort(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction)
    elif current_reaction == "The Dawnsinger":
        await the_dawnsinger(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction)
    elif current_reaction == "Jaricho Commit":
        await jaricho_commit(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction)
    elif current_reaction == "Vamii Industrial Complex":
        await vamii_industrial_complex(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction)
    elif current_reaction == "Shard of the Deceiver":
        await shard_of_the_deceiver(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction)
    elif current_reaction == "Avatar of Khaine":
        await avatar_of_khaine(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction)
    elif current_reaction == "Salvaged Battlewagon":
        await salvaged_battlewagon(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction)
    elif current_reaction == "Blood Claw Pack":
        await blood_claw_pack(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction)