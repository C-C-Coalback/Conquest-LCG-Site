async def twisted_laboratory(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == "1":
        player_being_hit = self.p1
    else:
        player_being_hit = self.p2
    can_continue = True
    if player_being_hit.name_player == secondary_player.name_player:
        possible_interrupts = secondary_player.interrupt_cancel_target_check(-2, unit_pos)
        if possible_interrupts:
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
        if player_being_hit.headquarters[unit_pos].get_card_type() == "Army":
            player_being_hit.set_blanked_given_pos(-2, unit_pos, exp="EOP")
            primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                        self.action_object.position_of_actioned_card[1])
            await self.send_update_message(
                "Twisted Laboratory used on " + player_being_hit.headquarters[unit_pos].get_name()
                + ", located at HQ, position " + str(unit_pos))
            self.action_object.position_of_actioned_card = (-1, -1)
            self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not an army unit.")
