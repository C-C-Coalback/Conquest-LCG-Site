async def supply_line_incursion(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if player_owning_card.get_card_type_given_pos(planet_pos, unit_pos) == "Support":
        can_continue = True
        is_support = True
        if player_owning_card.name_player == secondary_player.name_player:
            possible_interrupts = secondary_player.interrupt_cancel_target_check(
                -2, unit_pos, targeting_support=is_support, event=True)
            if secondary_player.get_immune_to_enemy_events(-2, unit_pos):
                can_continue = False
                await self.send_update_message("Immune to enemy events.")
            elif possible_interrupts:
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
            player_owning_card.exhaust_given_pos(planet_pos, unit_pos)
            if player_owning_card.headquarters[unit_pos].get_limited():
                primary_player.draw_card()
                primary_player.add_resources(1)
            await primary_player.dark_eldar_event_played()
            primary_player.resolve_played_any_event()
            self.action_cleanup()
