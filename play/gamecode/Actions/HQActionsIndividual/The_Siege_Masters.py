async def the_siege_masters(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == secondary_player.get_number():
        if secondary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Support":
            if secondary_player.get_ready_given_pos(planet_pos, unit_pos):
                can_continue = True
                possible_interrupts = secondary_player.interrupt_cancel_target_check(
                    -2, unit_pos, targeting_support=True, event=True)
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
                    secondary_player.exhaust_given_pos(planet_pos, unit_pos)
                    self.resolving_search_box = True
                    self.what_to_do_with_searched_card = "DRAW"
                    self.traits_of_searched_card = None
                    self.card_type_of_searched_card = "Support"
                    self.faction_of_searched_card = None
                    self.max_cost_of_searched_card = 999
                    self.all_conditions_searched_card_required = True
                    self.no_restrictions_on_chosen_card = False
                    primary_player.number_cards_to_search = 8
                    for i in range(len(primary_player.headquarters)):
                        if primary_player.get_ability_given_pos(-2, i) == "Gladius Strike Force":
                            if primary_player.headquarters[i].counter > 0:
                                primary_player.number_cards_to_search += 2
                    if len(primary_player.deck) > primary_player.number_cards_to_search:
                        self.cards_in_search_box = primary_player.deck[:primary_player.number_cards_to_search]
                    else:
                        self.cards_in_search_box = primary_player.deck[:len(primary_player.deck)]
                    self.name_player_who_is_searching = primary_player.name_player
                    self.number_who_is_searching = primary_player.number
                    primary_player.resolve_played_any_event()
                    self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not ready.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not a support.")
