async def leviathan_hive_ship(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if reaction.chosen_first_card:
        card = primary_player.get_card_in_discard(primary_player.aiming_reticle_coords_discard)
        primary_player.add_card_to_planet(card, chosen_planet, already_exhausted=True)
        del primary_player.discard[primary_player.aiming_reticle_coords_discard]
        primary_player.aiming_reticle_coords_discard = None
        self.delete_reaction()
