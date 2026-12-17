async def wraithbone_armour(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if not self.action_object.chosen_first_card:
        if game_update_string[1] == secondary_player.get_number():
            zero_attack = False
            for i in range(primary_player.count_units_at_planet(planet_pos)):
                if primary_player.get_card_given_pos(planet_pos, i).attack == 0:
                    zero_attack = True
            if zero_attack:
                if secondary_player.get_damage_given_pos(planet_pos, unit_pos) > 0:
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
                        self.action_object.misc_target_unit = (planet_pos, unit_pos)
                        secondary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
                        self.action_object.chosen_first_card = True
    else:
        if planet_pos == self.action_object.misc_target_unit[0]:
            og_pla, og_pos = self.action_object.misc_target_unit
            secondary_player.remove_damage_from_pos(og_pla, og_pos, 1)
            player_owning_card.resolve_moved_damage_to_pos(planet_pos, unit_pos, 1)
            secondary_player.reset_aiming_reticle_in_play(og_pla, og_pos)
            self.action_cleanup()
