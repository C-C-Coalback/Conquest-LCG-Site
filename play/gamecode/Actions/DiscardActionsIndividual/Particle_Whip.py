async def particle_whip(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard):
    if chosen_discard == int(primary_player.number):
        card = self.preloaded_find_card(primary_player.discard[pos_discard])
        if card.get_is_unit():
            primary_player.shuffle_card_in_discard_into_deck(pos_discard)
            self.action_object.misc_counter += 1
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not a unit.")

