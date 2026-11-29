async def imotekh_the_stormlord(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.number:
        if self.action_object.chosen_first_card:
            if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == self.action_object.misc_misc:
                if not primary_player.get_unique_given_pos(planet_pos, unit_pos) and not\
                        primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Elite"):
                    og_card = self.preloaded_find_card(self.action_object.misc_target_player)
                    primary_player.get_card_given_pos(planet_pos, unit_pos).new_armorbane = og_card.armorbane
                    primary_player.get_card_given_pos(planet_pos, unit_pos).new_ambush = og_card.ambush
                    primary_player.get_card_given_pos(planet_pos, unit_pos).new_mobile = og_card.mobile
                    primary_player.get_card_given_pos(planet_pos, unit_pos).new_brutal = og_card.brutal
                    primary_player.get_card_given_pos(planet_pos, unit_pos).new_sweep = og_card.sweep
                    primary_player.get_card_given_pos(planet_pos, unit_pos).new_area_effect = og_card.area_effect
                    primary_player.get_card_given_pos(planet_pos, unit_pos).new_ranged = og_card.ranged
                    primary_player.get_card_given_pos(planet_pos, unit_pos).new_limited = og_card.limited
                    primary_player.get_card_given_pos(planet_pos, unit_pos).new_lumbering = og_card.lumbering
                    primary_player.get_card_given_pos(planet_pos, unit_pos).new_unstoppable = og_card.unstoppable
                    primary_player.get_card_given_pos(planet_pos, unit_pos).new_flying = og_card.flying
                    primary_player.get_card_given_pos(planet_pos, unit_pos).new_additional_resources_command_struggle = \
                        og_card.additional_resources_command_struggle
                    primary_player.get_card_given_pos(planet_pos, unit_pos).new_additional_cards_command_struggle = \
                        og_card.additional_cards_command_struggle
                    primary_player.get_card_given_pos(planet_pos, unit_pos).new_ability = self.action_object.misc_target_player
                    primary_player.get_card_given_pos(planet_pos, unit_pos).new_ability_has_action_in_play = og_card.get_has_action_while_in_play()
                    primary_player.get_card_given_pos(planet_pos, unit_pos).new_ability_allowed_phases_action_in_play = og_card.get_allowed_phases_while_in_play()
                    card_name = primary_player.get_name_given_pos(planet_pos, unit_pos)
                    await self.send_update_message(card_name + " at " +
                                                self.planet_array[planet_pos] + " gained " +
                                                self.action_object.misc_target_player + "'s text box!")
                    self.action_cleanup()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                    "Imotekh cannot target Elites or unique units.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                "Type mismatch with the card removed from the game.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target", 
                                              "A card in the discard must be removed first.")
