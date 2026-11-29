async def crypt_of_saint_camila(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if self.action_object.chosen_first_card:
        if self.get_blue_icon(chosen_planet):
            card = primary_player.get_card_in_hand(primary_player.aiming_reticle_coords_hand)
            if card is None:
                return None
            primary_player.add_card_to_planet(card, chosen_planet)
            primary_player.remove_card_from_hand(primary_player.aiming_reticle_coords_hand)
            primary_player.aiming_reticle_coords_hand = None
            self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Planet is not a technological (blue) planet.")
