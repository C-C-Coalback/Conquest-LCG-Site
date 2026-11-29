async def missile_pod(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    resolved_something = False
    can_continue = True
    if game_update_string[1] == secondary_player.number:
        if secondary_player.get_card_type_given_pos(-2, unit_pos) == "Army":
            resolved_something = True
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
                self.nullify_context = "Event Action"
            if can_continue:
                self.queue_special_damage_begins_sound()
                secondary_player.assign_damage_to_pos(-2, unit_pos, 3, by_enemy_unit=False)
                self.action_cleanup()
    if not resolved_something:
        if player_owning_card.get_card_type_given_pos(-2, unit_pos) == "Support":
            if player_owning_card.name_player == secondary_player.name_player:
                possible_interrupts = secondary_player.interrupt_cancel_target_check(
                    -2, unit_pos, targeting_support=True)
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
                if player_owning_card.get_ability_given_pos(planet_pos, unit_pos) == "Reveal The Blade":
                    primary_player.discard_card_at_random()
                    primary_player.discard_card_at_random()
                player_owning_card.destroy_card_in_hq(unit_pos)
                self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not an army unit or support.")
