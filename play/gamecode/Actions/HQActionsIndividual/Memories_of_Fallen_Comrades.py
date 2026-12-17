async def memories_of_fallen_comrades(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.get_number():
        if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Support":
            if (planet_pos, unit_pos) != self.action_object.misc_target_unit:
                if primary_player.headquarters[unit_pos].get_damage() > 0:
                    primary_player.headquarters[unit_pos].decrease_damage(1)
                    self.action_object.misc_counter += 1
                    self.action_object.misc_target_unit = (planet_pos, unit_pos)
                    if self.action_object.misc_counter > 1:
                        self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Already removed a damage from that support.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not a support.")
