async def brood_chamber(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if not self.action_object.chosen_first_card:
        if secondary_player.get_number() == game_update_string[1]:
            choices = secondary_player.get_keywords_given_pos(planet_pos, unit_pos)
            if choices:
                self.action_object.misc_target_planet = planet_pos
                if len(choices) == 1:
                    self.misc_target_choice = choices[0]
                    await self.send_update_message(
                        "Only one keyword: skipping asking which one to take."
                    )
                else:
                    self.choices_available = choices
                    self.name_player_making_choices = primary_player.name_player
                    self.choice_context = "Keyword copied from Brood Chamber"
                self.action_object.chosen_first_card = True
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "No keywords to copy on that card.")
    else:
        if primary_player.get_number() == game_update_string[1]:
            if planet_pos == self.action_object.misc_target_planet:
                if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                    if self.misc_target_choice == "Brutal":
                        primary_player.get_card_given_pos(planet_pos, unit_pos).brutal_eop = True
                    if self.misc_target_choice == "Armorbane":
                        primary_player.get_card_given_pos(planet_pos, unit_pos).armorbane_eop = True
                    if self.misc_target_choice == "Flying":
                        primary_player.get_card_given_pos(planet_pos, unit_pos).flying_eop = True
                    if self.misc_target_choice == "Mobile":
                        primary_player.get_card_given_pos(planet_pos, unit_pos).mobile_eop = True
                    if self.misc_target_choice == "Ranged":
                        primary_player.get_card_given_pos(planet_pos, unit_pos).ranged_eop = True
                    if self.misc_target_choice == "Area Effect":
                        primary_player.get_card_given_pos(planet_pos, unit_pos).area_effect_eop = \
                            self.stored_area_effect_value
                    primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                                self.action_object.position_of_actioned_card[1])
                    name = primary_player.get_name_given_pos(planet_pos, unit_pos)
                    if self.misc_target_choice == "Area Effect":
                        self.misc_target_choice += " (" + str(self.stored_area_effect_value) + ")"
                    await self.send_update_message(
                        name + " gained " + self.misc_target_choice + "."
                    )
                    self.action_cleanup()
                    self.action_object.position_of_actioned_card = (-1, -1)
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Card is not an army unit.")
