async def the_emperors_warrant(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if not self.action_object.chosen_first_card:
        if not secondary_player.check_for_warlord(planet_pos):
            if game_update_string[1] == secondary_player.number:
                if secondary_player.get_ready_given_pos(planet_pos, unit_pos):
                    can_continue = True
                    possible_interrupts = secondary_player.interrupt_cancel_target_check(
                        planet_pos, unit_pos, event=True)
                    if secondary_player.get_immune_to_enemy_card_abilities(planet_pos, unit_pos):
                        can_continue = False
                        await self.send_update_message("Immune to enemy card abilities.")
                    elif secondary_player.get_immune_to_enemy_events(planet_pos, unit_pos):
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
                        secondary_player.exhaust_given_pos(planet_pos, unit_pos, card_effect=True)
                        self.action_object.misc_counter = secondary_player.get_attack_given_pos(planet_pos, unit_pos)
                        self.action_object.misc_target_planet = planet_pos
                        self.action_object.misc_target_unit = (planet_pos, unit_pos)
                        self.action_object.chosen_first_card = True
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Card is not ready.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Opponent has a warlord at that planet.")
    elif self.action_object.misc_target_planet == planet_pos:
        if game_update_string[1] == "1":
            player_being_hit = self.p1
        else:
            player_being_hit = self.p2
        can_continue = True
        if secondary_player.get_number() == game_update_string[1]:
            possible_interrupts = secondary_player.interrupt_cancel_target_check(planet_pos, unit_pos, event=True)
            if planet_pos == self.action_object.misc_target_unit[0] and unit_pos == self.action_object.misc_target_unit[1]:
                can_continue = False
                await self.send_update_message("Can't hit itself.")
            elif secondary_player.get_immune_to_enemy_card_abilities(planet_pos, unit_pos):
                can_continue = False
                await self.send_update_message("Immune to enemy card abilities.")
            elif secondary_player.get_immune_to_enemy_events(planet_pos, unit_pos):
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
                self.cost_card_nullified = 2
                self.nullify_string = "/".join(game_update_string)
                self.first_player_nullified = primary_player.name_player
                self.nullify_context = "Event Action"
        if can_continue:
            self.queue_special_damage_begins_sound()
            player_being_hit.assign_damage_to_pos(planet_pos, unit_pos, self.action_object.misc_counter, by_enemy_unit=False)
            primary_player.resolve_played_any_event()
            self.action_cleanup()
