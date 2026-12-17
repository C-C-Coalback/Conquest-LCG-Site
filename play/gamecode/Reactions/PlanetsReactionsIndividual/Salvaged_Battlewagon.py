async def salvaged_battlewagon(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if reaction.chosen_first_card:
        if abs(chosen_planet - planet_pos) == 1:
            card_name = primary_player.cards[primary_player.aiming_reticle_coords_hand]
            card = self.preloaded_find_card(card_name)
            primary_player.add_card_to_planet(card, chosen_planet)
            primary_player.remove_card_from_hand(primary_player.aiming_reticle_coords_hand)
            primary_player.aiming_reticle_coords_hand = None
            self.mask_jain_zar_check_reactions(primary_player, secondary_player)
            self.delete_reaction()
