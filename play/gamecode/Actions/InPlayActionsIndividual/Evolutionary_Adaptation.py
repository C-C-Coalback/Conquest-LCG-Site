async def evolutionary_adaptation(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if self.action_object.chosen_first_card:
        if primary_player.get_number() == game_update_string[1]:
            if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army" and \
                    primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Kroot"):
                can_continue = True
                possible_interrupts = []
                if player_owning_card.name_player == primary_player.name_player:
                    possible_interrupts = secondary_player.intercept_check()
                if player_owning_card.name_player == secondary_player.name_player:
                    possible_interrupts = secondary_player.interrupt_cancel_target_check(
                        planet_pos, unit_pos, intercept_possible=True, event=True)
                    if secondary_player.get_immune_to_enemy_card_abilities(planet_pos, unit_pos):
                        can_continue = False
                        await self.send_update_message("Immune to enemy card abilities.")
                    elif secondary_player.get_immune_to_enemy_events(planet_pos, unit_pos):
                        can_continue = False
                        await self.send_update_message("Immune to enemy events.")
                if possible_interrupts and can_continue:
                    can_continue = False
                    await self.send_update_message("Some sort of interrupt may be used.")
                    self.choices_available = possible_interrupts
                    self.choices_available.insert(0, "No Interrupt")
                    self.name_player_making_choices = secondary_player.name_player
                    self.choice_context = "Interrupt Effect?"
                    self.nullified_card_name = self.action_object.action_chosen
                    self.cost_card_nullified = 0
                    self.nullify_string = "/".join(game_update_string)
                    self.first_player_nullified = primary_player.name_player
                    self.nullify_context = "In Play Action"
                if can_continue:
                    if self.misc_target_choice == "Brutal":
                        primary_player.get_card_given_pos(planet_pos, unit_pos).brutal_eor = True
                    if self.misc_target_choice == "Armorbane":
                        primary_player.get_card_given_pos(planet_pos, unit_pos).armorbane_eor = True
                    if self.misc_target_choice == "Flying":
                        primary_player.get_card_given_pos(planet_pos, unit_pos).flying_eor = True
                    if self.misc_target_choice == "Mobile":
                        primary_player.get_card_given_pos(planet_pos, unit_pos).mobile_eor = True
                    if self.misc_target_choice == "Ranged":
                        primary_player.get_card_given_pos(planet_pos, unit_pos).ranged_eor = True
                    if self.misc_target_choice == "Area Effect":
                        primary_player.get_card_given_pos(planet_pos, unit_pos).area_effect_eor = \
                            self.stored_area_effect_value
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
                                                  "Card is not a Kroot unit.")
