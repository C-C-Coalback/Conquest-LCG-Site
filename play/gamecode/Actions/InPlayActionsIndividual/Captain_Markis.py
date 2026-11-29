async def captain_markis(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if planet_pos == self.action_object.misc_target_planet:
        if not self.action_object.chosen_first_card:
            if primary_player.get_number() == game_update_string[1]:
                if primary_player.get_card_given_pos(planet_pos, unit_pos).get_faction() == "Astra Militarum" \
                        and primary_player.get_card_given_pos(planet_pos, unit_pos).get_card_type() != "Warlord":
                    if self.action_object.position_of_actioned_card == (planet_pos, unit_pos):
                        self.action_object.position_of_actioned_card = (-1, -1)
                    elif self.action_object.position_of_actioned_card[1] > unit_pos:
                        self.action_object.position_of_actioned_card = (self.action_object.position_of_actioned_card[0],
                                                          self.action_object.position_of_actioned_card[1] - 1)
                    self.action_object.chosen_first_card = True
                    primary_player.sacrifice_card_in_play(planet_pos, unit_pos)
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Captain Markis can only sacrifice Astra Militarum units.")
        else:
            can_continue = True
            possible_interrupts = []
            if player_owning_card.name_player == primary_player.name_player:
                possible_interrupts = secondary_player.intercept_check()
            if player_owning_card.name_player == secondary_player.name_player:
                possible_interrupts = secondary_player.interrupt_cancel_target_check(
                    planet_pos, unit_pos, intercept_possible=True)
                if secondary_player.get_immune_to_enemy_card_abilities(planet_pos, unit_pos):
                    can_continue = False
                    await self.send_update_message("Immune to enemy card abilities.")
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
                if player_owning_card.get_card_given_pos(planet_pos, unit_pos).get_card_type() != "Warlord":
                    player_owning_card.exhaust_given_pos(planet_pos, unit_pos, card_effect=True)
                    self.action_object.chosen_second_card = True
                    if self.action_object.position_of_actioned_card != (-1, -1):
                        primary_player.reset_aiming_reticle_in_play(planet_pos, self.action_object.position_of_actioned_card[1])
                    try:
                        self.mask_jain_zar_check_actions(primary_player, secondary_player)
                    except:
                        pass
                    self.action_cleanup()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Card is a warlord unit.")
