async def warp_rift(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if not self.action_object.chosen_first_card:
        self.action_object.chosen_first_card = True
        self.action_object.misc_target_planet = chosen_planet
        await self.send_update_message("Chose " + self.planet_array[chosen_planet] +
                                       " as first target for Warp Rift")
    else:
        if abs(self.action_object.misc_target_planet - chosen_planet) == 1:
            temp = self.planet_array[chosen_planet]
            self.planet_array[chosen_planet] = self.planet_array[self.action_object.misc_target_planet]
            self.planet_array[self.action_object.misc_target_planet] = temp
            temp = self.replaced_planets[chosen_planet]
            self.replaced_planets[chosen_planet] = self.replaced_planets[self.action_object.misc_target_planet]
            self.replaced_planets[self.action_object.misc_target_planet] = temp
            temp = self.original_planet_array[chosen_planet]
            self.original_planet_array[chosen_planet] = self.original_planet_array[self.action_object.misc_target_planet]
            self.original_planet_array[self.action_object.misc_target_planet] = temp
            primary_player.discard_card_from_hand(primary_player.aiming_reticle_coords_hand)
            primary_player.aiming_reticle_coords_hand = None
            primary_player.resolve_played_any_event()
            self.action_cleanup()
