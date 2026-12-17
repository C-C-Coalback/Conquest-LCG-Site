async def crown_of_control(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.number:
        if self.action_object.misc_target_planet == planet_pos:
            if primary_player.get_damage_given_pos(planet_pos, unit_pos) > 0:
                primary_player.remove_damage_from_pos(planet_pos, unit_pos, 1, healing=True)
                self.action_object.misc_counter += 1
                if self.action_object.misc_counter > 1:
                    self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Must remove damage from units at the same planet.")
