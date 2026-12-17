async def blackmanes_hunt(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    warlord_planet = primary_player.warlord_commit_location
    new_planet = int(game_update_string[1])
    if abs(warlord_planet - new_planet) == 1:
        primary_player.commit_warlord_to_planet_from_planet(warlord_planet, new_planet)
        primary_player.resolve_played_any_event()
        self.delete_reaction()
        primary_player.discard_card_from_hand(primary_player.aiming_reticle_coords_hand)
        primary_player.aiming_reticle_coords_hand = None
