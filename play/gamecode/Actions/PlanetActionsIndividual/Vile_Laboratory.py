async def vile_laboratory(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if not self.action_object.chosen_first_card:
        valid = False
        for i in range(secondary_player.count_units_at_planet(chosen_planet)):
            if not secondary_player.get_card_given_pos(chosen_planet, i).check_for_a_trait(
                    "Vehicle", secondary_player.etekh_trait):
                valid = True
        if valid:
            self.action_object.chosen_first_card = True
            self.action_object.misc_target_planet = chosen_planet
            planet_name = self.planet_array[chosen_planet]
            self.action_object.player_with_action = secondary_player.name_player
            await self.send_update_message(
                planet_name + " chosen as the target for Vile Laboratory."
            )
        else:
            planet_name = self.planet_array[chosen_planet]
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "No valid targets for Vile Laboratory at " + planet_name + "!")
    elif self.action_object.chosen_first_card and self.action_object.chosen_second_card:
        if abs(chosen_planet - self.action_object.misc_target_planet) == 1:
            primary_player.reset_aiming_reticle_in_play(self.action_object.misc_target_unit[0], self.action_object.misc_target_unit[1])
            secondary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                          self.action_object.position_of_actioned_card[1])
            primary_player.move_unit_to_planet(self.action_object.misc_target_unit[0], self.action_object.misc_target_unit[1], chosen_planet)
            self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Adjacent planet movement only.")
