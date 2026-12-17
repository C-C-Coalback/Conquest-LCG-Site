async def drudgery(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if self.action_object.chosen_first_card:
        card = self.preloaded_find_card(self.misc_target_choice)
        primary_player.add_card_to_planet(card, chosen_planet)
        primary_player.aiming_reticle_coords_discard = None
        primary_player.discard.remove(self.misc_target_choice)
        if primary_player.optimized_protocol_check():
            self.create_reaction("Optimized Protocol", primary_player.name_player,
                                 (int(primary_player.get_number()), chosen_planet, -1))
        primary_player.resolve_played_any_event()
        self.action_cleanup()
