async def pinning_razorback(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if self.action_object.position_of_actioned_card[0] == planet_pos:
        if secondary_player.number == game_update_string[1]:
            if secondary_player.get_card_type_given_pos(planet_pos, unit_pos) != "Warlord":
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
                    secondary_player.get_card_given_pos(planet_pos, unit_pos).cannot_be_declared_as_attacker = True
                    primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                                self.action_object.position_of_actioned_card[1])
                    self.mask_jain_zar_check_actions(primary_player, secondary_player)
                    self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is a warlord unit.")
