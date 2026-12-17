async def eldritch_storm(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if secondary_player.get_number() == game_update_string[1]:
        if self.action_object.misc_counter[planet_pos]:
            if secondary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                if not secondary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Elite"):
                    can_continue = True
                    possible_interrupts = secondary_player.interrupt_cancel_target_check(
                        planet_pos, unit_pos, event=True)
                    if secondary_player.get_immune_to_enemy_card_abilities(planet_pos, unit_pos):
                        can_continue = False
                        await self.send_update_message("Immune to enemy card abilities.")
                    elif secondary_player.get_immune_to_enemy_events(planet_pos, unit_pos, power=True):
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
                        self.queue_special_damage_begins_sound()
                        self.action_object.misc_counter[planet_pos] = False
                        secondary_player.assign_damage_to_pos(planet_pos, unit_pos, 2, by_enemy_unit=False)
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Card is an Elite unit.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not an army unit.")
