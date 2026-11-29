async def inevitable_betrayal(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if secondary_player.number == game_update_string[1]:
        if self.action_object.misc_target_planet == -1 or self.action_object.misc_target_planet == planet_pos:
            if secondary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                if secondary_player.get_damage_given_pos(planet_pos, unit_pos) == 0:
                    secondary_player.set_blanked_given_pos(planet_pos, unit_pos)
                    secondary_player.set_aiming_reticle_in_play(planet_pos, unit_pos, "red")
                    self.action_object.misc_target_planet = planet_pos
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Unit is damaged.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not an army unit.")
