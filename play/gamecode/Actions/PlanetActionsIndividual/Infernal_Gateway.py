async def infernal_gateway(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if not self.action_object.chosen_first_card:
        await self.send_update_message("Choose a valid unit first")
    else:
        pos_hand = primary_player.aiming_reticle_coords_hand_2
        pos_planet = int(game_update_string[1])
        card = self.preloaded_find_card(primary_player.cards[pos_hand])
        unit_pos = primary_player.add_card_to_planet(card, pos_planet)
        if unit_pos != -1:
            primary_player.get_card_given_pos(pos_planet, unit_pos).set_sacrifice_end_of_phase(True)
            primary_player.remove_card_from_hand(pos_hand)
            primary_player.aiming_reticle_coords_hand = None
            primary_player.aiming_reticle_coords_hand_2 = None
            self.action_cleanup()
