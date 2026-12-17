async def pattern_ix_immolator(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if planet_pos == self.action_object.position_of_actioned_card[0]:
        if not self.action_object.chosen_first_card:
            if game_update_string[1] == secondary_player.get_number():
                if secondary_player.get_card_type_given_pos(planet_pos, unit_pos) != "Warlord":
                    secondary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
                    self.action_object.misc_misc.append((planet_pos, unit_pos))
                    self.action_object.misc_counter = self.action_object.misc_counter - 1
                    if self.action_object.misc_counter < 1:
                        self.action_object.chosen_first_card = True
                        self.action_object.misc_counter = secondary_player.command_struggles_won_this_phase - 1
                        await self.send_update_message("Now place " + str(self.action_object.misc_counter) + " faith.")
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Pattern IX Immolator cannot target warlords.")
        else:
            if player_owning_card.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                player_owning_card.increase_faith_given_pos(planet_pos, unit_pos, 1)
                self.action_object.misc_counter = self.action_object.misc_counter - 1
                if self.action_object.misc_counter < 1:
                    primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                                self.action_object.position_of_actioned_card[1])
                    while self.action_object.misc_misc:
                        i = 0
                        num_times_shown_up = 0
                        current_pla, current_pos = self.action_object.misc_misc[0]
                        while i < len(self.action_object.misc_misc):
                            if self.action_object.misc_misc[i] == (current_pla, current_pos):
                                num_times_shown_up += 1
                                del self.action_object.misc_misc[i]
                                i = i - 1
                            i = i + 1
                        self.queue_special_damage_begins_sound()
                        secondary_player.assign_damage_to_pos(current_pla, current_pos, num_times_shown_up,
                                                              rickety_warbuggy=True)
                    self.action_object.misc_misc = None
                    self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not an army unit.")
