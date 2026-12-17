async def klan_totem(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if reaction.chosen_first_card:
        if chosen_planet != self.round_number:
            card = self.preloaded_find_card(reaction.misc_player_storage)
            primary_player.put_card_into_reserve(card, chosen_planet, payment=False)
            del primary_player.discard[primary_player.aiming_reticle_coords_discard]
            primary_player.aiming_reticle_coords_discard = None
            self.delete_reaction()
