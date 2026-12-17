async def painboy_surjery(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.get_number():
        if self.action_object.misc_target_unit == (-1, -1) or self.action_object.misc_target_unit == (planet_pos, unit_pos):
            if primary_player.check_if_faction_given_pos(planet_pos, unit_pos, "Orks", own_event=True):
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
                                primary_player.resolve_played_any_event()
                                self.action_cleanup()
                            else:
                                primary_player.deck.append(primary_player.deck[0])
                                del primary_player.deck[0]
                                primary_player.assign_damage_to_pos(planet_pos, unit_pos, 1, by_enemy_unit=False)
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
