async def soul_seizure(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if self.action_object.chosen_first_card:
        card = self.preloaded_find_card(secondary_player.discard[secondary_player.aiming_reticle_coords_discard])
        primary_player.add_card_to_planet(card, chosen_planet, is_owner_of_card=False)
        del secondary_player.discard[secondary_player.aiming_reticle_coords_discard]
        secondary_player.aiming_reticle_coords_discard = None
        await primary_player.dark_eldar_event_played()
        primary_player.torture_event_played("Soul Seizure")
        primary_player.resolve_played_any_event()
        self.action_cleanup()
