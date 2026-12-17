async def rapid_assault(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if not self.action_object.chosen_second_card and self.action_object.chosen_first_card:
        card = primary_player.get_card_in_hand(primary_player.aiming_reticle_coords_hand)
        if card is None:
            return None
        self.action_object.chosen_second_card = True
        primary_player.add_card_to_planet(card, chosen_planet, already_exhausted=True)
        primary_player.remove_card_from_hand(primary_player.aiming_reticle_coords_hand)
        primary_player.aiming_reticle_coords_hand = None
        if self.get_red_icon(chosen_planet):
            self.action_object.misc_counter = 0
            self.action_object.misc_target_planet = chosen_planet
            await self.send_update_message("Rapid Assault can ready units at the planet")
        else:
            primary_player.resolve_played_any_event()
            self.action_cleanup()
