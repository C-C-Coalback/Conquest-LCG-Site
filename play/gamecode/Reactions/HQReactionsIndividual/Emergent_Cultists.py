async def emergent_cultists(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction):
    if game_update_string[1] == secondary_player.get_number():
        if secondary_player.get_card_type_given_pos(-2, unit_pos) == "Support":
            can_continue = True
            possible_interrupts = secondary_player.interrupt_cancel_target_check(
                -2, unit_pos, targeting_support=True)
            if possible_interrupts:
                can_continue = False
                await self.send_update_message("Some sort of interrupt may be used.")
                self.choices_available = possible_interrupts
                self.choices_available.insert(0, "No Interrupt")
                self.name_player_making_choices = secondary_player.name_player
                self.choice_context = "Interrupt Effect?"
                self.nullified_card_name = current_reaction
                self.cost_card_nullified = 0
                self.nullify_string = "/".join(game_update_string)
                self.first_player_nullified = primary_player.name_player
                self.nullify_context = "In Play Reaction"
            if can_continue:
                secondary_player.exhaust_given_pos(-2, unit_pos)
                self.delete_reaction()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              current_reaction + " can only target supports.")

