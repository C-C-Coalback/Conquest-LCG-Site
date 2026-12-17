async def the_dance_without_end(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction):
    if not reaction.chosen_first_card:
        if chosen_discard == int(primary_player.number):
            card = primary_player.get_card_in_discard(pos_discard)
            if card.get_card_type() == "Army" and card.check_for_a_trait("Harlequin") and \
                    (card.get_name() in primary_player.cards_recently_discarded):
                primary_player.cards.append(card.get_name())
                primary_player.remove_card_from_discard(pos_discard)
                self.misc_target_choice = card.get_name()
                await self.send_update_message("Choose card to deploy. Must have a different name.")
                reaction.chosen_first_card = True
