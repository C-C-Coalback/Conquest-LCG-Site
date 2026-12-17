async def clearcut_refuge(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == "1":
        player_being_hit = self.p1
    else:
        player_being_hit = self.p2
    unit_pos = int(game_update_string[2])
    if player_being_hit.headquarters[unit_pos].get_is_unit():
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
                self.cost_card_nullified = self.amount_spend_for_tzeentch_firestorm
                self.nullify_string = "/".join(game_update_string)
                self.first_player_nullified = primary_player.name_player
                self.nullify_context = "In Play Action"
        if can_continue:
            highest_cost = player_being_hit.get_highest_cost_units()
            player_being_hit.increase_health_of_unit_at_pos(-2, unit_pos, highest_cost, expiration="EOP")
            name_unit = player_being_hit.get_name_given_pos(-2, unit_pos)
            await self.send_update_message(name_unit + " gained +" + str(highest_cost) + " HP.")
            self.action_cleanup()
