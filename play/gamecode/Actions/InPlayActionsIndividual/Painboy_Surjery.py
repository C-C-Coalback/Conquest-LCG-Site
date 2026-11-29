async def painboy_surjery(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.get_number():
        if self.action_object.misc_target_unit == (-1, -1) or self.action_object.misc_target_unit == (planet_pos, unit_pos):
            if primary_player.check_if_faction_given_pos(planet_pos, unit_pos, "Orks", own_event=True):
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
                    if not primary_player.deck:
                        primary_player.resolve_played_any_event()
                        self.action_cleanup()
                    else:
                        card_name = primary_player.deck[0]
                        card = self.preloaded_find_card(card_name)
                        self.action_object.misc_target_unit = (planet_pos, unit_pos)
                        await self.send_update_message("Revealed a " + card.get_name())
                        if card.get_card_type() == "Attachment":
                            if not card.planet_attachment:
                                if primary_player.attach_card(card, planet_pos, unit_pos):
                                    del primary_player.deck[0]
                                    primary_player.shuffle_deck()
                                    primary_player.resolve_played_any_event()
                                    self.action_cleanup()
                                else:
                                    primary_player.deck.append(primary_player.deck[0])
                                    del primary_player.deck[0]
                                    primary_player.assign_damage_to_pos(planet_pos, unit_pos, 1,
                                                                        by_enemy_unit=False)
                            else:
                                primary_player.deck.append(primary_player.deck[0])
                                del primary_player.deck[0]
                                primary_player.assign_damage_to_pos(planet_pos, unit_pos, 1, by_enemy_unit=False)
                        else:
                            primary_player.deck.append(primary_player.deck[0])
                            del primary_player.deck[0]
                            primary_player.assign_damage_to_pos(planet_pos, unit_pos, 1, by_enemy_unit=False)
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not an Orks unit.")
